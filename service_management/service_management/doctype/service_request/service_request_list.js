frappe.listview_settings["Service Request"] = {
	onload(listview) {
		frappe.realtime.off("service_request_created");
		frappe.realtime.on("service_request_created", (data) => {
			frappe.call("service_management.realtime.get_request_count").then((r) => {
				frappe.show_alert({
					message: __("New request {0}. Total: {1}", [data.name, r.message]),
					indicator: "green",
				});
			});
			listview.refresh();
		});
	},
};
