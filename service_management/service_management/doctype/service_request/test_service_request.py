import frappe
from frappe.tests import IntegrationTestCase
from frappe.utils import add_days, today

from service_management.api import create_request

# We create our own test data, so skip Frappe's automatic test records
IGNORE_TEST_RECORD_DEPENDENCIES = ["Customer", "Item", "Employee"]

TEST_USER = "no_access@example.com"


class IntegrationTestServiceRequest(IntegrationTestCase):
	def setUp(self):
		self.customer = self.make_customer()
		self.item = self.make_item()

	def tearDown(self):
		frappe.set_user("Administrator")
		frappe.db.rollback()

	def make_customer(self):
		name = frappe.db.get_value("Customer", {"customer_name": "_Test SR Customer"})
		if name:
			return name
		doc = frappe.get_doc({"doctype": "Customer", "customer_name": "_Test SR Customer"})
		return doc.insert().name

	def make_item(self):
		if frappe.db.exists("Item", "_Test SR Item"):
			return "_Test SR Item"
		doc = frappe.get_doc(
			{
				"doctype": "Item",
				"item_code": "_Test SR Item",
				"item_group": frappe.db.get_value("Item Group", {"is_group": 0}),
				"stock_uom": "Nos",
				"is_stock_item": 0,
			}
		)
		return doc.insert().name

	def make_request(self, **kwargs):
		values = {
			"doctype": "Service Request",
			"customer": self.customer,
			"item": self.item,
			"request_date": today(),
			"sla_date": add_days(today(), 3),
		}
		values.update(kwargs)
		return frappe.get_doc(values)

	# 1. Normal save
	def test_save_request(self):
		doc = self.make_request(description="  Screen broken  ").insert()
		self.assertEqual(doc.status, "Open")
		self.assertEqual(doc.description, "Screen broken")

	# 2. SLA date rule
	def test_sla_date_before_request_date(self):
		doc = self.make_request(sla_date=add_days(today(), -1))
		self.assertRaises(frappe.ValidationError, doc.insert)

	# 3. Amount calculation
	def test_amount_calculation(self):
		doc = self.make_request(
			spare_parts=[
				{"item": self.item, "qty": 2, "rate": 100},
				{"item": self.item, "qty": 1, "rate": 50},
			]
		).insert()
		self.assertEqual(doc.spare_parts[0].amount, 200)
		self.assertEqual(doc.total_amount, 250)

	# 4. API
	def test_create_request_api(self):
		result = create_request(self.customer, self.item, add_days(today(), 3))
		self.assertTrue(frappe.db.exists("Service Request", result["name"]))

	# 5. Permission
	def test_user_without_role_cannot_create(self):
		if not frappe.db.exists("User", TEST_USER):
			frappe.get_doc(
				{
					"doctype": "User",
					"email": TEST_USER,
					"first_name": "No Access",
					"send_welcome_email": 0,
				}
			).insert()
		frappe.set_user(TEST_USER)
		self.assertRaises(
			frappe.PermissionError,
			create_request,
			self.customer,
			self.item,
			add_days(today(), 3),
		)
