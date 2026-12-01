from django.test import TestCase
from django.contrib.auth.models import User

class AuthTests(TestCase):
    def test_redirects_to_login(self):
        r = self.client.get("/")
        self.assertRedirects(r, "/accounts/login/?next=/", fetch_redirect_response=False)
    def test_signup_then_access(self):
        r = self.client.post("/accounts/signup/", {"username": "newuser", "password1": "Str0ngPass!234", "password2": "Str0ngPass!234"})
        self.assertEqual(r.status_code, 302)
        self.assertEqual(self.client.get("/").status_code, 200)
    def test_login_existing(self):
        User.objects.create_user("bob", password="Str0ngPass!234")
        self.client.post("/accounts/login/", {"username": "bob", "password": "Str0ngPass!234"})
        self.assertEqual(self.client.get("/destinations/").status_code in (200, 404), True)
