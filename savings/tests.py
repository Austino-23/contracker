from django.test import TestCase


class PublicSignupTests(TestCase):
    def test_landing_page_offers_account_creation(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'href="/register/"')
        self.assertContains(response, "Create a new account")

    def test_registration_page_uses_auth_layout_without_dashboard_navigation(self):
        response = self.client.get("/register/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Create a member account")
        self.assertNotContains(response, 'id="sidebar"')
        self.assertNotContains(response, "Workspace")
