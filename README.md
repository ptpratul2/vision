# Vision

Vision is a Frappe app that extends [Frappe HRMS](https://github.com/frappe/hrms) with REST APIs and server-side logic for the **Vision HRMS mobile app** by Octavision Software Solutions Pvt Ltd. It covers day-to-day employee workflows—check-in/out, geofencing, leave and attendance, manager approvals, payroll visibility, and push notifications—while adding reporting and payroll-related customizations on the desk.

- **Website:** https://vision.octavision.in  
- **Documentation:** https://vision.octavision.in/docs  
- **Support:** https://vision.octavision.in/support  
- **Terms:** https://vision.octavision.in/terms  
- **Privacy:** https://vision.octavision.in/privacy  

## Features

### Mobile APIs (`vision.api2`)

| Area | Capabilities |
|------|----------------|
| **Attendance & shifts** | Current shift summary, check-in/out, geofence logging (single and batch), daily/monthly attendance views, shift reminders, auto checkout |
| **Leave & comp-off** | Pending requests, approval actions; extends HRMS Attendance, Compensatory Leave, and Leave Policy Assignment |
| **Approvals** | Pending approvals queue, approve/reject with reasons, approver team status |
| **Payroll** | Salary slip details, PDF download for employees |
| **Expenses** | Expense totals and pending expense claims |
| **Location** | Location log batches, historical path maps, branch units, location health checks |
| **Notifications** | FCM token storage, push on App Announcement / App Push Notification, optional HQ FCM proxy |
| **HR admin** | Create employee with user, update profile/face embedding fields, login metadata |

### Desk extensions

- Custom DocTypes (announcements, push notifications, branch units, weekly off masters, location logs, and related settings).
- Overrides for **Attendance**, **Attendance Request**, **Compensatory Leave Request**, **Leave Policy Assignment**, and **Salary Slip**.
- Scheduled jobs for attendance policy, holiday sandwich rules, salary component history, and shift reminders.
- HR reports (monthly attendance, overtime, shift attendance, late entry summary, and related).

## Requirements

- **Frappe Framework** v16 (`version-16` branch)
- **ERPNext** v16 (installed automatically as an HRMS dependency)
- **HRMS** v16 (`frappe/hrms`, `version-16` branch)
- **Python** 3.14 (required by Frappe v16)
- **MariaDB** 10.6+ and **Redis**

Python packages used by this app (installed into the bench env): `google-auth`, `requests`.

## Installation

```bash
# New bench on Frappe v16
bench init frappe-bench --frappe-branch version-16
cd frappe-bench

bench get-app --branch version-16 erpnext
bench get-app --branch version-16 hrms
bench get-app https://github.com/<your-org>/vision  # or a local path

bench new-site site1.local
bench --site site1.local install-app erpnext
bench --site site1.local install-app hrms
bench --site site1.local install-app vision
```

`required_apps` in `hooks.py` ensures HRMS from `frappe/hrms` is present before Vision is used on Frappe Cloud.

## Configuration

### Firebase Cloud Messaging

1. Add your Firebase service account JSON to the site:  
   `sites/<site>/private/files/firebase-service-account.json`
2. Submit **App Push Notification** or **App Announcement** documents to send FCM messages to employees with tokens stored on **Employee Helper**.

### Optional HQ FCM proxy

Set `hq_url` (and optionally `hq_fcm_proxy_method`) in `site_config.json` if you use `vision.api2.get_fcm_url()` to route FCM notifications through an HQ proxy instead of direct FCM:

```json
{
  "hq_url": "https://hq.example.com"
}
```

### Branch & Site Settings

- **Vision HR Settings** (per branch) controls mobile feature flags, `attendance_by`, `app_version`, `salary_slip_print_format`, `shift_end_cushion`, and `device_binding` (when `vision.api2.validate_device_on_login` is enabled in `auth_hooks`). Salary slip PDFs use branch print format when set, otherwise the **Salary Slip** DocType default print format.
- Optional `site_config.json` keys:
  - `announcement_base_url`: Base URL prefix for relative `App Announcement` images (defaults to the current site URL via `frappe.utils.get_url()`).
  - `salary_slip_print_format`: Site-wide override for `download_salary_slip_pdf` (overrides branch settings).
  - `vision_prorated_leave_types`: List of Leave Types prorated monthly in `CustomLeavePolicyAssignment` (defaults to `["Casual Leave", "Sick Leave"]`).
  - `vision_joining_cutoff_day`: Day-of-month joining cutoff for first-month leave eligibility (defaults to `15`).

## Development

```bash
pip install ruff pre-commit
ruff check vision --select E9,F63,F7,F82,F821
pre-commit run --all-files
```

CI runs a full bench on Frappe v16 with ERPNext, HRMS, and Vision, then:

```bash
bench --site test_site run-tests --app vision --module vision.tests.test_vision_app --lightmode
```

## License

MIT — Copyright (c) 2026 Octavision Software Solutions Pvt Ltd. See [license.txt](license.txt).

## Publisher contact

App email (support contact in hooks): **support@octavision.in**