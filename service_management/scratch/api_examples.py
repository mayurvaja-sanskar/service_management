import frappe
from frappe.utils import add_days, today


def _make_service_request():
    """Helper: ek Draft Service Request banata hai (insert nahi karta)."""
    customer = frappe.db.get_value("Customer", {}, "name")
    item = frappe.db.get_value("Item", {}, "name")
    employee = frappe.db.get_value("Employee", {"status": "Active"}, "name")

    doc = frappe.new_doc("Service Request")
    doc.customer = customer
    doc.item = item
    doc.assigned_to = employee
    doc.request_date = today()
    doc.sla_date = add_days(today(), 3)
    doc.priority = "Medium"
    doc.description = "Scratch test: Document API"
    return doc


def doc_api_demo():
    doc = _make_service_request()
    doc.insert()
    print("Inserted:", doc.name, "| docstatus:", doc.docstatus)

    doc = frappe.get_doc("Service Request", doc.name)
    print("Loaded:", doc.name, "| description:", doc.description)

    doc.description = "Scratch test: updated"
    doc.save()
    print("Saved, description:", doc.description)

    doc.submit()
    print("Submitted, docstatus:", doc.docstatus)

    doc.cancel()
    print("Cancelled, docstatus:", doc.docstatus)

    frappe.delete_doc("Service Request", doc.name)
    print("Deleted:", doc.name)

    frappe.db.commit()


def cached_lazy_demo():
    doc = _make_service_request()
    doc.append("spare_parts", {
        "item": doc.item,
        "qty": 2,
        "rate": 100,
    })
    doc.insert()
    name = doc.name
    print("Created:", name)

    d1 = frappe.get_doc("Service Request", name)
    print("get_doc ->", d1.description)

    d2 = frappe.get_cached_doc("Service Request", name)
    print("get_cached_doc ->", d2.description)

    d3 = frappe.get_lazy_doc("Service Request", name)
    print("get_lazy_doc parent field ->", d3.description)
    print("get_lazy_doc child rows ->", len(d3.spare_parts))

    d1.description = "Changed for cache test"
    d1.save()
    d4 = frappe.get_cached_doc("Service Request", name)
    print("get_cached_doc after save ->", d4.description)

    frappe.delete_doc("Service Request", name)
    frappe.db.commit()


def db_api_demo():
    doc = _make_service_request()
    doc.insert()
    name = doc.name
    print("Created:", name)

    # 1. get_value: ek field, aur kai fields
    print("get_value (1 field) ->", frappe.db.get_value("Service Request", name, "priority"))
    print("get_value (kai fields) ->", frappe.db.get_value("Service Request", name, ["customer", "priority"], as_dict=True))

    # 2. exists
    print("exists (hai) ->", frappe.db.exists("Service Request", name))
    print("exists (nahi hai) ->", frappe.db.exists("Service Request", "SR-NAHI-HAI"))

    # 3. count
    print("count (sab) ->", frappe.db.count("Service Request"))
    print("count (Medium) ->", frappe.db.count("Service Request", {"priority": "Medium"}))

    # 4. get_all aur get_list
    rows = frappe.db.get_all(
        "Service Request",
        filters={"priority": "Medium"},
        fields=["name", "customer", "priority"],
        order_by="creation desc",
        limit=3,
    )
    print("get_all ->", rows)
    print("get_list ->", frappe.db.get_list("Service Request", fields=["name"], limit=3))

    # 5. set_value: seedha DB update
    frappe.db.set_value("Service Request", name, "description", "Changed by set_value")
    print("after set_value ->", frappe.db.get_value("Service Request", name, "description"))

    # 6. set_single_value: Single DocType (purani value wapas rakhenge)
    old = frappe.db.get_single_value("Print Settings", "repeat_header_footer")
    frappe.db.set_single_value("Print Settings", "repeat_header_footer", 0 if old else 1)
    print("single value:", old, "->", frappe.db.get_single_value("Print Settings", "repeat_header_footer"))
    frappe.db.set_single_value("Print Settings", "repeat_header_footer", old)
    print("single value restored ->", frappe.db.get_single_value("Print Settings", "repeat_header_footer"))

    # Cleanup
    frappe.delete_doc("Service Request", name)
    frappe.db.commit()


def qb_sql_demo():
    from frappe.query_builder.functions import Sum

    # Test data: 1 Service Request with 2 spare parts
    doc = _make_service_request()
    doc.append("spare_parts", {"item": doc.item, "qty": 2, "rate": 100})
    doc.append("spare_parts", {"item": doc.item, "qty": 3, "rate": 50})
    doc.insert()
    name = doc.name
    print("Created:", name)

    # 1. v16 aggregate dict syntax (priority-wise count)
    rows = frappe.db.get_all(
        "Service Request",
        fields=["priority", {"COUNT": "name", "as": "total"}],
        group_by="priority",
    )
    print("aggregate dict ->", rows)

    # 2. frappe.qb: join + sum (har Service Request ki total qty)
    SR = frappe.qb.DocType("Service Request")
    SRP = frappe.qb.DocType("Service Request Part")
    query = (
        frappe.qb.from_(SR)
        .join(SRP)
        .on(SRP.parent == SR.name)
        .select(SR.name, SR.customer, Sum(SRP.qty).as_("total_qty"))
        .where(SR.name == name)
        .groupby(SR.name, SR.customer)
    )
    print("qb join ->", query.run(as_dict=True))

    # 3. frappe.db.sql: SAHI tareeka (parameters ke saath)
    result = frappe.db.sql(
        "select name, priority from `tabService Request` where name = %(name)s",
        {"name": name},
        as_dict=True,
    )
    print("db.sql (safe) ->", result)

    # GALAT tareeka (kabhi mat karna, SQL injection ka khatra):
    # frappe.db.sql(f"select name from `tabService Request` where name = '{name}'")

    # Cleanup
    frappe.delete_doc("Service Request", name)
    frappe.db.commit()


def permission_commit_demo():
    # 1. get_all vs get_list (Guest user ban ke dekhte hain)
    frappe.set_user("Guest")
    try:
        print("get_all as Guest ->", len(frappe.db.get_all("Service Request", limit=3)), "rows")
        try:
            rows = frappe.db.get_list("Service Request", limit=3)
            print("get_list as Guest ->", rows)
        except frappe.PermissionError:
            print("get_list as Guest -> PermissionError (permission nahi hai)")
    finally:
        frappe.set_user("Administrator")

    # 2. rollback: insert karke bina commit ke rollback
    doc = _make_service_request()
    doc.insert()
    name = doc.name
    print("insert ke baad exists ->", frappe.db.exists("Service Request", name))
    frappe.db.rollback()
    print("rollback ke baad exists ->", frappe.db.exists("Service Request", name))

    # 3. commit: insert, commit, phir rollback (ab record bachta hai)
    doc = _make_service_request()
    doc.insert()
    name = doc.name
    frappe.db.commit()
    frappe.db.rollback()
    print("commit ke baad rollback, exists ->", frappe.db.exists("Service Request", name))

    # Cleanup
    frappe.delete_doc("Service Request", name)
    frappe.db.commit()
