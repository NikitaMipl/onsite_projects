frappe.ui.form.on("Project Budget", {
  refresh(frm) {
    if (!frm.is_new()) frm.add_custom_button(__("Summary"), () =>
      frappe.set_route("query-report", "Project Budget Summary", { project: frm.doc.project }));
  },
});
