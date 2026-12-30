import frappe
from frappe.utils import today


def enqueue_overdue_alerts():
	frappe.enqueue(
		"service_management.tasks.send_overdue_alerts",
		queue="short",
		timeout=300,
		job_id="overdue_alerts",
		deduplicate=True,
	)


def send_overdue_alerts():
	requests = frappe.get_all(
		"Service Request",
		filters={
			"sla_date": ["<", today()],
			"docstatus": ["<", 2],
			"status": ["not in", ["Completed", "Closed"]],
			"assigned_to": ["is", "set"],
		},
		fields=["name", "assigned_to"],
	)
	if not requests:
		return

	users = dict(
		frappe.get_all(
			"Employee",
			filters={"name": ["in", [r.assigned_to for r in requests]], "user_id": ["is", "set"]},
			fields=["name", "user_id"],
			as_list=True,
		)
	)

	sent = {
		(log.for_user, log.document_name)
		for log in frappe.get_all(
			"Notification Log",
			filters={
				"document_type": "Service Request",
				"document_name": ["in", [r.name for r in requests]],
				"subject": ["like", "%crossed its SLA%"],
				"creation": [">=", today()],
			},
			fields=["for_user", "document_name"],
		)
	}

	for request in requests:
		user = users.get(request.assigned_to)
		if not user or (user, request.name) in sent:
			continue

		# one failed alert must not stop the others
		frappe.db.savepoint("overdue_alert")
		try:
			frappe.get_doc(
				{
					"doctype": "Notification Log",
					"for_user": user,
					"type": "Alert",
					"subject": f"Service Request {request.name} has crossed its SLA date",
					"document_type": "Service Request",
					"document_name": request.name,
				}
			).insert(ignore_permissions=True)
		except Exception:
			frappe.db.rollback(save_point="overdue_alert")
			frappe.log_error(title=f"Overdue alert failed: {request.name}")
