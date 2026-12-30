app_name = "service_management"
app_title = "Service Management"
app_publisher = "sanskar technolab"
app_description = "t13"
app_email = "mayur.v@sanskartechnolab.com"
app_license = "mit"

# Apps
# ------------------

required_apps = ["erpnext"]

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "service_management",
# 		"logo": "/assets/service_management/logo.png",
# 		"title": "Service Management",
# 		"route": "/service_management",
# 		"has_permission": "service_management.api.permission.has_app_permission",
# 	}
# ]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `service_management/dock/service_management/service_management.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/service_management/css/service_management.css"
# app_include_js = "/assets/service_management/js/service_management.js"

# include js, css files in header of web template
# web_include_css = "/assets/service_management/css/service_management.css"
# web_include_js = "/assets/service_management/js/service_management.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "service_management/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "service_management/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "service_management.utils.jinja_methods",
# 	"filters": "service_management.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "service_management.install.before_install"
# after_install = "service_management.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "service_management.uninstall.before_uninstall"
# after_uninstall = "service_management.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "service_management.utils.before_app_install"
# after_app_install = "service_management.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "service_management.utils.before_app_uninstall"
# after_app_uninstall = "service_management.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "service_management.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "service_management.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "service_management.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["service_management.search.awesomebar_results"]

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"service_management.tasks.all"
# 	],
# 	"daily": [
# 		"service_management.tasks.daily"
# 	],
# 	"hourly": [
# 		"service_management.tasks.hourly"
# 	],
# 	"weekly": [
# 		"service_management.tasks.weekly"
# 	],
# 	"monthly": [
# 		"service_management.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "service_management.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "service_management.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "service_management.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "service_management.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["service_management.utils.before_request"]
# after_request = ["service_management.utils.after_request"]

# Job Events
# ----------
# before_job = ["service_management.utils.before_job"]
# after_job = ["service_management.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"service_management.auth.validate"
# ]

# on_social_login = "service_management.auth.on_social_login"

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

doc_events = {
	"Service Request": {
		"after_insert": [
			"service_management.notifications.send_request_email",
			"service_management.realtime.on_request_created",
		],
	}
}

jinja = {
	"methods": ["service_management.jinja_utils.days_left"],
	"filters": ["service_management.jinja_utils.inr"],
}

permission_query_conditions = {
	"Service Request": "service_management.permissions.service_request_query",
}

has_permission = {
	"Service Request": "service_management.permissions.service_request_has_permission",
}

sr_roles = ["SR Technician", "SR Supervisor", "SR Manager"]

fixtures = [
	*globals().get("fixtures", []),
	{"dt": "Role", "filters": [["name", "in", sr_roles]]},
	{"dt": "Role Profile", "filters": [["name", "=", "SR Technician Profile"]]},
	{
		"dt": "Custom DocPerm",
		"filters": [["parent", "in", ["Service Request", "Customer", "Item", "Employee"]]],
	},
	{
		"dt": "Workflow State",
		"filters": [["name", "in", ["Draft", "Pending Supervisor", "Pending Manager", "Approved"]]],
	},
	{"dt": "Workflow Action Master", "filters": [["name", "in", ["Send", "Approve"]]]},
	{"dt": "Workflow", "filters": [["name", "=", "Service Request Approval"]]},
]

fixtures.append({"dt": "Letter Head", "filters": [["name", "=", "Service Letter Head"]]})
fixtures.append({"dt": "Report", "filters": [["name", "=", "Service Request Columns"]]})
scheduler_events = {"hourly": ["service_management.tasks.enqueue_overdue_alerts"]}
