import json
import os

import frappe

_FIREBASE_SERVICE_ACCOUNT_FILE = "firebase-service-account.json"


def get_firebase_service_account_path():
	return frappe.get_site_path("private", "files", _FIREBASE_SERVICE_ACCOUNT_FILE)


def _resolved_firebase_credentials_path():
	allowed_dir = os.path.realpath(frappe.get_site_path("private", "files"))
	resolved = os.path.realpath(get_firebase_service_account_path())
	expected = os.path.join(allowed_dir, _FIREBASE_SERVICE_ACCOUNT_FILE)
	if resolved != expected:
		frappe.throw(frappe._("Invalid Firebase credentials path."))
	return resolved


def load_firebase_service_account():
	"""Load Firebase JSON from the site's private files folder (fixed filename)."""
	path = _resolved_firebase_credentials_path()
	if not os.path.isfile(path):
		return None
	# Path is fixed under site private/files; basename checked above.
	with open(path, encoding="utf-8") as cred_file:  # nosemgrep: frappe-security-file-traversal
		return json.load(cred_file)