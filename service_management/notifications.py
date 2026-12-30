import frappe
from frappe.utils import escape_html


def send_request_email(doc, method=None):
	email = frappe.db.get_value("User", doc.owner, "email")
	if not email:
		return

	try:
		frappe.sendmail(
			recipients=[email],
			subject=f"Service Request {doc.name} created",
			message=f"<p>Request for {escape_html(doc.customer)} created. SLA date: {doc.sla_date}</p>",
			reference_doctype=doc.doctype,
			reference_name=doc.name,
		)
	except frappe.OutgoingEmailError:
		frappe.log_error(title="Service Request email failed")
