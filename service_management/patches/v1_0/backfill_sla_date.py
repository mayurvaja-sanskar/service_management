import frappe
from frappe.utils import add_days


def execute():
	# Only rows with no SLA date, so running it again changes nothing
	requests = frappe.get_all(
		"Service Request",
		filters={"sla_date": ["is", "not set"]},
		fields=["name", "request_date", "creation"],
	)

	for row in requests:
		base_date = row.request_date or row.creation
		frappe.db.set_value(
			"Service Request",
			row.name,
			"sla_date",
			add_days(base_date, 3),
			update_modified=False,
		)
