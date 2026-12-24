import frappe
from frappe.model.document import Document

class OnsiteExpense(Document):
    def validate(self):
        if self.amount <= 0:
            frappe.throw("Amount must be more than zero")
