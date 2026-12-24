import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def after_install():
    create_custom_fields({"Material Request": [dict(fieldname="custom_project",
        label="Project", fieldtype="Link", options="Project",
        insert_after="material_request_type")]})
    for name in ("Travel", "Food", "Labour", "Tools", "Transport", "Other"):
        if not frappe.db.exists("Site Expense Type", name):
            frappe.get_doc({"doctype": "Site Expense Type", "expense_type": name}).insert(
                ignore_permissions=True)

def set_row_project(doc, method=None):
    project = doc.get("custom_project") or doc.get("project")
    for row in doc.items:
        if project and not row.project:
            row.project = project
