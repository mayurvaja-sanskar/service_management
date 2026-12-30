import frappe
from frappe.utils import flt, fmt_money

from service_management.sla import get_days_left


def days_left(sla_date):
	return get_days_left(sla_date)


def inr(value):
	return fmt_money(flt(value), currency="INR")


def render_summary(name):
	doc = frappe.get_doc("Service Request", name)
	doc.check_permission("read")

	template = "{{ doc.name }}: {{ days_left(doc.sla_date) }} days left, total {{ total | inr }}"
	total = sum(flt(row.amount) for row in doc.spare_parts)
	return frappe.render_template(template, {"doc": doc, "total": total})  # nosemgrep
