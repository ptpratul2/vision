import frappe

LEGACY_SALARY_SLIP_PRINT_FORMAT = "Vaaman Salary Slip Head Office"


def execute():
    """Seed branch print format on existing sites that used the legacy hardcoded default."""
    if not frappe.db.exists("Print Format", LEGACY_SALARY_SLIP_PRINT_FORMAT):
        return
    if not frappe.db.table_exists("Vision HR Settings"):
        return

    for name in frappe.get_all("Vision HR Settings", pluck="name"):
        doc = frappe.get_doc("Vision HR Settings", name)
        if doc.get("salary_slip_print_format"):
            continue
        doc.salary_slip_print_format = LEGACY_SALARY_SLIP_PRINT_FORMAT
        doc.flags.ignore_permissions = True
        doc.save()