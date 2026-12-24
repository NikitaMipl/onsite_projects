app_name = "onsite_projects"
app_title = "Onsite Projects"
app_publisher = "Manschaft IT"
app_description = "Custom app created for onsite projects"
app_email = "nikita.dhumal@manschaft.com"
app_license = "gpl-3.0"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "onsite_projects",
# 		"logo": "/assets/onsite_projects/logo.png",
# 		"title": "Onsite Projects",
# 		"route": "/onsite_projects",
# 		"has_permission": "onsite_projects.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/onsite_projects/css/onsite_projects.css"
# app_include_js = "/assets/onsite_projects/js/onsite_projects.js"

# include js, css files in header of web template
# web_include_css = "/assets/onsite_projects/css/onsite_projects.css"
# web_include_js = "/assets/onsite_projects/js/onsite_projects.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "onsite_projects/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "onsite_projects/public/icons.svg"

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

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "onsite_projects.utils.jinja_methods",
# 	"filters": "onsite_projects.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "onsite_projects.install.before_install"
# after_install = "onsite_projects.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "onsite_projects.uninstall.before_uninstall"
# after_uninstall = "onsite_projects.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "onsite_projects.utils.before_app_install"
# after_app_install = "onsite_projects.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "onsite_projects.utils.before_app_uninstall"
# after_app_uninstall = "onsite_projects.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "onsite_projects.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "onsite_projects.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "onsite_projects.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["onsite_projects.search.awesomebar_results"]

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

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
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
# 		"onsite_projects.tasks.all"
# 	],
# 	"daily": [
# 		"onsite_projects.tasks.daily"
# 	],
# 	"hourly": [
# 		"onsite_projects.tasks.hourly"
# 	],
# 	"weekly": [
# 		"onsite_projects.tasks.weekly"
# 	],
# 	"monthly": [
# 		"onsite_projects.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "onsite_projects.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "onsite_projects.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "onsite_projects.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["onsite_projects.utils.before_request"]
# after_request = ["onsite_projects.utils.after_request"]

# Job Events
# ----------
# before_job = ["onsite_projects.utils.before_job"]
# after_job = ["onsite_projects.utils.after_job"]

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
# 	"onsite_projects.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


# onsite-budget
required_apps = ["erpnext"]
doctype_js = {"Project": "public/js/project.js"}
override_doctype_dashboards = {"Project": "onsite_projects.overrides.project_dashboard.get_data"}
after_install = "onsite_projects.setup.install.after_install"
after_migrate = "onsite_projects.setup.install.after_install"
doc_events = {
    "Material Request": {"before_validate": "onsite_projects.setup.install.set_row_project"},
    "Stock Entry": {"before_validate": "onsite_projects.setup.install.set_row_project"},
}

# v16-apps-screen
add_to_apps_screen = [{
    "name": "onsite_projects",
    "logo": "/assets/onsite_projects/logo.svg",
    "title": "Onsite Projects",
    "route": "/desk/project",
}]
