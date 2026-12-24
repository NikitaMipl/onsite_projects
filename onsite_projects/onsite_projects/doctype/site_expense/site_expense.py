import frappe
from frappe.model.document import Document

class SiteExpense(Document):
    def validate(self):
        if any(r.amount <= 0 for r in self.expenses):
            frappe.throw("Every amount must be more than zero")
        self.total = sum(r.amount for r in self.expenses)
