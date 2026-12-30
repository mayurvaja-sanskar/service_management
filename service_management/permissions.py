import frappe


def is_only_supervisor(user):
	roles = frappe.get_roles(user)
	return "SR Supervisor" in roles and "SR Manager" not in roles


def service_request_query(user=None):
	user = user or frappe.session.user
	if is_only_supervisor(user):
		return "`tabService Request`.owner != 'Guest'"
	return ""


def service_request_has_permission(doc, ptype=None, user=None):
	user = user or frappe.session.user
	if is_only_supervisor(user) and doc.owner == "Guest":
		return False
	return True
