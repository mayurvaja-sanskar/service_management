import frappe
from frappe.utils import today


def enqueue_overdue_alerts():
	names = frappe.get_all(
		"Service Request",
		filters={
			"sla_date": ["<", today()],
			"docstatus": ["<", 2],
			"status": ["not in", ["Completed", "Cancelled"]],
		},
		pluck="name",
	)

	for name in names:
		frappe.enqueue(
			"service_management.tasks.send_overdue_alert",
			queue="short",
			timeout=300,
			job_id=f"overdue_alert::{name}",
			deduplicate=True,
			enqueue_after_commit=True,
			name=name,
		)


def send_overdue_alert(name):
	doc = frappe.get_doc("Service Request", name)
	if not doc.assigned_to:
		return

	user = frappe.db.get_value("Employee", doc.assigned_to, "user_id")
	if not user:
		return

	already_sent = frappe.db.exists(
		"Notification Log",
		{
			"for_user": user,
			"document_type": "Service Request",
			"document_name": name,
			"subject": ["like", "%crossed its SLA%"],
			"creation": [">=", today()],
		},
	)
	if already_sent:
		return

	frappe.get_doc(
		{
			"doctype": "Notification Log",
			"for_user": user,
			"type": "Alert",
			"subject": f"Service Request {name} has crossed its SLA date",
			"document_type": "Service Request",
			"document_name": name,
		}
	).insert(ignore_permissions=True)
