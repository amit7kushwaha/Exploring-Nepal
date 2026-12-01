from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Inquiry

class InquiryTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_user('tester', password='x'))

    def test_valid(self):
        r = self.client.post(reverse("inquiry_new"), {"name": "A", "email": "a@b.com", "message": "I want to visit Pokhara"})
        self.assertRedirects(r, reverse("inquiry_done"))
        self.assertEqual(Inquiry.objects.get().status, "new")
    def test_invalid(self):
        r = self.client.post(reverse("inquiry_new"), {"name": "A", "email": "bad", "message": "x"})
        self.assertEqual(r.status_code, 200); self.assertEqual(Inquiry.objects.count(), 0)
