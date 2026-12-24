frappe.ui.form.on("Project", {
  refresh(frm) {
    if (frm.is_new()) return;
    const project = frm.doc.name;
    const add = (label, fn) => frm.add_custom_button(__(label), fn, __("Site"));
    add("Material Request", () => frappe.new_doc("Material Request", { custom_project: project }));
    add("Material Used", () => frappe.new_doc("Stock Entry",
      { stock_entry_type: "Material Issue", project }));
    add("Onsite Expense", () => frappe.new_doc("Onsite Expense", { project }));
    add("Assign Task", () => frappe.prompt([
      { fieldname: "subject", label: "Task", fieldtype: "Data", reqd: 1 },
      { fieldname: "user", label: "Assign To", fieldtype: "Link", options: "User", reqd: 1 },
    ], async (v) => {
      const task = await frappe.db.insert({ doctype: "Task", project, subject: v.subject });
      await frappe.call("frappe.desk.form.assign_to.add",
        { doctype: "Task", name: task.name, assign_to: [v.user] });
      frappe.show_alert(__("Task assigned"));
    }, __("Assign Task")));
    add("Budget", async () => {
      const r = await frappe.db.get_value("Project Budget", { project }, "name");
      r.message.name ? frappe.set_route("Form", "Project Budget", r.message.name)
        : frappe.new_doc("Project Budget", { project });
    });
  },
});
