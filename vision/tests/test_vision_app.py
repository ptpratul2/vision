import frappe
from frappe.tests.utils import FrappeTestCase


class TestVisionApp(FrappeTestCase):
	def test_vision_app_is_installed(self):
		self.assertIn("vision", frappe.get_installed_apps())

	def test_hooks_metadata(self):
		import vision.hooks as hooks

		self.assertEqual(hooks.app_name, "vision")
		self.assertEqual(hooks.app_license, "MIT")
		self.assertIn("frappe/hrms", hooks.required_apps)

	def test_get_google_access_token_without_credentials_file(self):
		from vision.api2 import get_google_access_token

		# No firebase JSON on CI sites; function should fail closed, not raise.
		self.assertIsNone(get_google_access_token())