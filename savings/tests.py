from django.contrib.auth import get_user_model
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

    def test_new_account_sees_member_navigation_not_admin_navigation(self):
        response = self.client.post("/register/", {
            "username": "newmember",
            "full_name": "New Member",
            "email": "newmember@example.com",
            "phone": "08012345678",
            "password1": "Strong-Password-987!",
            "password2": "Strong-Password-987!",
        })

        self.assertEqual(response.status_code, 302)
        user = get_user_model().objects.get(username="newmember")
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

        response = self.client.get("/dashboard/")

        self.assertContains(response, "My Contributions")
        self.assertContains(response, "My Payout")
        self.assertContains(response, "My History")
        self.assertNotContains(response, 'class="wave"')
        self.assertNotContains(response, "Members & Contributions")
        self.assertNotContains(response, "Ajo Rotation & Payouts")
        self.assertNotContains(response, "History, Reports & Settings")

    def test_admin_keeps_admin_navigation(self):
        user = get_user_model().objects.create_user(
            username="admin",
            password="Strong-Password-987!",
            is_staff=True,
        )
        self.client.force_login(user)

        response = self.client.get("/dashboard/")

        self.assertContains(response, "Members & Contributions")
        self.assertContains(response, "Ajo Rotation & Payouts")
        self.assertContains(response, "History, Reports & Settings")
        self.assertContains(response, 'class="wave"')
        self.assertNotContains(response, "My Contributions")
