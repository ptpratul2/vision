import frappe


DOCTYPE_RENAMES = (
    ("Vaaman Features Child", "Vision Features Child"),
    ("VaamanHR Settings", "Vision HR Settings"),
    ("Vaaman Leave Adjustment", "Vision Leave Adjustment"),
)


def execute():
    """Rename legacy Vaaman-prefixed DocTypes cleanly before model sync."""
    for old_name, new_name in DOCTYPE_RENAMES:
        if frappe.db.exists("DocType", old_name) and not frappe.db.exists("DocType", new_name):
            frappe.rename_doc(
                "DocType",
                old_name,
                new_name,
                force=True,
                show_alert=False,
                rebuild_search=False,
            )
