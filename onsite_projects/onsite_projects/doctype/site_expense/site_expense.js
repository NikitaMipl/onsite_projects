frappe.ui.form.on("Site Expense", {
  onload(frm) { if (frm.is_new()) frm.set_value("date", frappe.datetime.get_today()); },
});
