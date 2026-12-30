import frappe
from frappe import _
from frappe.utils import flt


def execute(filters=None):
	filters = filters or {}
	conditions = [["docstatus", "<", 2]]
	if filters.get("from_date"):
		conditions.append(["request_date", ">=", filters["from_date"]])
	if filters.get("to_date"):
		conditions.append(["request_date", "<=", filters["to_date"]])

	rows = frappe.get_list(
		"Service Request",
		filters=conditions,
		fields=["status", "total_amount"],
		limit_page_length=0,
	)

	summary = {}
	for row in rows:
		item = summary.setdefault(row.status, {"status": row.status, "requests": 0, "amount": 0})
		item["requests"] += 1
		item["amount"] += flt(row.total_amount)
	data = list(summary.values())

	columns = [
		{"label": _("Status"), "fieldname": "status", "fieldtype": "Data", "width": 180},
		{"label": _("Requests"), "fieldname": "requests", "fieldtype": "Int", "width": 120},
		{"label": _("Total Amount"), "fieldname": "amount", "fieldtype": "Currency", "width": 160},
	]
	chart = {
		"data": {
			"labels": [d["status"] for d in data],
			"datasets": [{"name": "Requests", "values": [d["requests"] for d in data]}],
		},
		"type": "bar",
	}
	report_summary = [
		{"label": _("Total Requests"), "value": len(rows), "datatype": "Int"},
		{"label": _("Total Amount"), "value": sum(d["amount"] for d in data), "datatype": "Currency"},
	]
	return columns, data, None, chart, report_summary
