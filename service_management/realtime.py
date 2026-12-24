import frappe


def on_request_created(doc, method=None):
	frappe.cache.delete_value("service_request_count")
	frappe.publish_realtime(
		"service_request_created",
		{"name": doc.name},
		doctype=doc.doctype,
		after_commit=True,
	)


@frappe.whitelist()
def get_request_count():
	frappe.has_permission("Service Request", "read", throw=True)

	count = frappe.cache.get_value("service_request_count")
	if count is None:
		count = frappe.db.count("Service Request")
		frappe.cache.set_value("service_request_count", count, expires_in_sec=60)
	return count
