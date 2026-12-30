import frappe
from frappe.rate_limiter import rate_limit
from frappe.utils import nowdate


@frappe.whitelist(methods=["GET"])
def get_request(name: str):
	doc = frappe.get_doc("Service Request", name)
	doc.check_permission("read")
	return doc.as_dict()


@frappe.whitelist(methods=["POST"])
def create_request(customer: str, item: str, sla_date: str, description: str | None = None):
	frappe.has_permission("Service Request", "create", throw=True)

	doc = frappe.get_doc(
		{
			"doctype": "Service Request",
			"customer": customer,
			"item": item,
			"request_date": nowdate(),
			"sla_date": sla_date,
			"description": description,
		}
	)
	doc.insert()
	return {"name": doc.name}


@frappe.whitelist(allow_guest=True, methods=["GET"])  # nosemgrep
@rate_limit(limit=5, seconds=60)
def get_status(name: str):
	status = frappe.db.get_value("Service Request", name, "status")
	return {"status": status}
