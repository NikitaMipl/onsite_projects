frappe.ui.form.on("Onsite Expense", {
  onload(frm) {
    if (!frm.is_new()) return;
    frm.set_value("date", frappe.datetime.get_today());
    frm.set_value("paid_by", frappe.session.user);
  },
});
