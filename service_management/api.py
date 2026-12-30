import frappe
from frappe.rate_limiter import rate_limit
from frappe.utils import nowdate


@frappe.whitelist(methods=["GET"])
def get_request(name: str):
	doc = frappe.get_doc("Service Request", name)
	doc.check_permission("read")
	doc.apply_fieldlevel_read_permissions()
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


@frappe.whitelist(methods=["GET"])
@rate_limit(limit=5, seconds=60)
def get_status(name: str):
	frappe.has_permission("Service Request", "read", doc=name, throw=True)
	status = frappe.db.get_value("Service Request", name, "status")
	return {"status": status}
