// Priority ke hisaab se SLA ke din
const SLA_DAYS = { High: 1, Medium: 3, Low: 7 };

frappe.ui.form.on("Service Request", {
	setup(frm) {
		frm.set_query("assigned_to", () => ({ filters: { status: "Active" } }));
		frm.set_query("item", () => ({ filters: { disabled: 0 } }));
	},

	onload(frm) {
		if (frm.is_new() && !frm.doc.request_date) {
			frm.set_value("request_date", frappe.datetime.get_today());
		}
		// Default priority ke liye bhi SLA date bharo
		if (frm.is_new() && !frm.doc.sla_date) {
			frm.trigger("priority");
		}
	},

	refresh(frm) {
		frm.toggle_enable("request_date", frm.is_new());
		add_buttons(frm);
	},

	// Priority badle to SLA date bharo
	priority(frm) {
		const days = SLA_DAYS[frm.doc.priority];
		if (days && frm.doc.request_date) {
			frm.set_value("sla_date", frappe.datetime.add_days(frm.doc.request_date, days));
		}
	},

	// Request date badle to priority wala logic dobara chalao
	request_date(frm) {
		frm.trigger("priority");
	},
});

frappe.ui.form.on("Service Request Part", {
	// Nayi row: qty pehle se 1
	spare_parts_add(frm, cdt, cdn) {
		frappe.model.set_value(cdt, cdn, "qty", 1);
	},

	// Row hatne par chhota message
	spare_parts_remove(frm) {
		frappe.show_alert(__("Spare part removed"));
	},

	// Row ko expand karke kholne par
	form_render(frm, cdt, cdn) {
		const row = locals[cdt][cdn];
		frappe.show_alert(__("Row {0} opened", [row.idx]));
	},

	qty: calculate_amount,
	rate: calculate_amount,
});

function calculate_amount(frm, cdt, cdn) {
	const row = locals[cdt][cdn];
	frappe.model.set_value(cdt, cdn, "amount", flt(row.qty) * flt(row.rate));
}
function add_buttons(frm) {
	if (!frm.is_new() && frm.doc.customer) {
		// xcall: seedha promise
		frm.add_custom_button(__("Customer History"), async () => {
			const count = await frappe.xcall("frappe.client.get_count", {
				doctype: "Service Request",
				filters: { customer: frm.doc.customer },
			});
			frappe.msgprint(__("Total requests: {0}", [count]));
		});
	}

	if (frm.doc.docstatus === 1 && frm.doc.status === "In Progress") {
		frm.add_custom_button(__("Mark Completed"), () => {
			frappe.prompt(
				{
					fieldname: "note",
					label: __("Completion Note"),
					fieldtype: "Small Text",
					reqd: 1,
				},
				({ note }) => {
					frappe.confirm(__("Request complete karni hai?"), () => {
						// call: options object wala tareeka
						frappe.call({
							method: "service_management.service_management.doctype.service_request.service_request.mark_completed",
							args: { name: frm.doc.name, note },
							freeze: true,
							callback: () => {
								frappe.show_alert({
									message: __("Completed"),
									indicator: "green",
								});
								frm.reload_doc();
							},
						});
					});
				}
			);
		});
	}
}
frappe.ui.form.on("Service Request", {
	refresh: update_fields,
	item: update_fields,
	status: update_fields,
	priority: update_fields,

	// Save se pehle check
	validate(frm) {
		if (frm.doc.sla_date < frm.doc.request_date) {
			frappe.msgprint(__("SLA Date, Request Date se pehle nahi ho sakti"));
			frappe.validated = false; // save ruk jayega
		}
	},

	before_save(frm) {
		frm.doc.description = (frm.doc.description || "").trim();
	},

	after_save() {
		frappe.show_alert(__("after_save chala"));
	},

	before_submit(frm) {
		if (!frm.doc.assigned_to) {
			frappe.msgprint(__("Pehle employee assign karo"));
			frappe.validated = false;
		}
	},

	on_submit() {
		frappe.show_alert(__("Request submit ho gayi"));
	},

	after_cancel() {
		frappe.show_alert(__("Request cancel ho gayi"));
	},
});

function update_fields(frm) {
	// Item chune bina spare parts hide
	frm.toggle_display("spare_parts", !!frm.doc.item);
	// In Progress mein employee zaroori
	frm.toggle_reqd("assigned_to", frm.doc.status === "In Progress");
	// High priority mein description zaroori
	const high = frm.doc.priority === "High";
	frm.toggle_reqd("description", high);
	frm.set_df_property(
		"description",
		"description",
		high ? __("Urgent: problem detail mein likho") : ""
	);
}
