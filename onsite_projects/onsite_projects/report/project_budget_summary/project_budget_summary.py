import frappe

def execute(filters=None):
    types = ("purchase", "cost", "sales", "profit", "profit_percent")
    columns = ["Project:Link/Project:160"] + [f"{k} {t}".replace("_", " ").title()
        + (":Percent:130" if t == "profit_percent" else ":Currency:130")
        for t in types for k in ("estimated", "actual")]
    f = {"project": filters.project} if filters and filters.get("project") else {}
    data = []
    for name in frappe.get_list("Project Budget", filters=f, pluck="name"):
        doc = frappe.get_doc("Project Budget", name)
        doc.calculate()
        data.append([doc.project] + [doc.get(f"{k}_{t}")
            for t in types for k in ("estimated", "actual")])
    return columns, data
