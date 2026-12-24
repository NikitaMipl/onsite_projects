import frappe
from frappe.model.document import Document

class ProjectBudget(Document):
    def onload(self):
        self.calculate()

    def validate(self):
        self.calculate()

    def calculate(self):
        for rows, key, actual, label in (
            (self.purchase, "category", purchase_actuals(self.project), "purchase"),
            (self.sales, "category", sales_actuals(self.project), "sales"),
            (self.expense, "expense_type", expense_actuals(self.project), "expense"),
        ):
            for name, value in actual.items():
                if value and name not in [r.get(key) for r in rows]:
                    self.append(label, {key: name})
            seen = set()
            for r in rows:
                r.actual = 0 if r.get(key) in seen else actual.get(r.get(key), 0)
                seen.add(r.get(key))
        for r in self.onsite:
            r.estimated = (r.persons or 0) * (r.days or 0) * (r.rate_per_day or 0)
            r.actual = (r.actual_man_days or 0) * (r.rate_per_day or 0)
        total = lambda rows, field: sum(r.get(field) or 0 for r in rows)
        costs = self.purchase + self.expense + self.onsite
        for kind in ("estimated", "actual"):
            self.set(kind + "_cost", total(costs, kind))
            self.set(kind + "_sales", total(self.sales, kind))
            self.set(kind + "_purchase", total(self.purchase, kind))
            profit = self.get(kind + "_sales") - self.get(kind + "_cost")
            sales = self.get(kind + "_sales")
            self.set(kind + "_profit", profit)
            self.set(kind + "_profit_percent", profit * 100 / sales if sales else 0)

CATEGORY = """case when i.item_group = 'AMC' then 'AMC'
    when i.is_stock_item = 1 then 'Material' else 'Services' end"""

def purchase_actuals(project):
    material = frappe.db.sql("""select coalesce(sum(d.amount), 0)
        from `tabStock Entry Detail` d join `tabStock Entry` s on s.name = d.parent
        where s.docstatus = 1 and s.purpose = 'Material Issue' and d.project = %s""", project)[0][0]
    out = {"Material": material}
    for category, value in frappe.db.sql(f"""select {CATEGORY}, sum(d.base_net_amount)
        from `tabPurchase Invoice Item` d join `tabPurchase Invoice` p on p.name = d.parent
        join `tabItem` i on i.name = d.item_code
        where p.docstatus = 1 and i.is_stock_item = 0 and d.project = %s
        group by 1""", project):
        out[category] = out.get(category, 0) + value
    return out

def sales_actuals(project):
    return dict(frappe.db.sql(f"""select {CATEGORY}, sum(d.base_net_amount)
        from `tabSales Invoice Item` d join `tabSales Invoice` s on s.name = d.parent
        join `tabItem` i on i.name = d.item_code
        where s.docstatus = 1 and coalesce(nullif(d.project, ''), s.project) = %s
        group by 1""", project))

def expense_actuals(project):
    return dict(frappe.db.sql("""select expense_type, sum(amount) from (
        select d.expense_type, d.amount from `tabSite Expense Detail` d
        join `tabSite Expense` s on s.name = d.parent
        where s.docstatus = 1 and s.project = %(p)s
        union all
        select expense_type, amount from `tabOnsite Expense`
        where docstatus = 1 and project = %(p)s) x group by expense_type""", {"p": project}))
