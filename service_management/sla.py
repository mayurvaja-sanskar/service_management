import frappe
from frappe.utils import add_days, cint, cstr, date_diff, flt, fmt_money, getdate, now_datetime, nowdate


def get_default_sla_date(days=3):
	return add_days(nowdate(), cint(days))


def get_days_left(sla_date):
	if not sla_date:
		return None
	return date_diff(getdate(sla_date), nowdate())


def get_request_summary(name):
	doc = frappe.get_doc("Service Request", name)
	doc.check_permission("read")

	total = sum(flt(row.amount) for row in doc.spare_parts)

	return {
		"name": doc.name,
		"days_left": get_days_left(doc.sla_date),
		"total": fmt_money(total, currency="INR"),
		"generated_on": cstr(now_datetime()),
	}
