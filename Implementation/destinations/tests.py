from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Destination

class DestinationTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_user('tester', password='x'))
        Destination.objects.create(name="Pokhara", region="Gandaki", activity="Lakes", summary="s", description="d", status="published")
        Destination.objects.create(name="Hidden", region="X", activity="Y", summary="s", description="d", status="draft")
    def test_only_published_visible(self):
        r = self.client.get(reverse("destination_list"))
        self.assertContains(r, "Pokhara"); self.assertNotContains(r, "Hidden")
    def test_search(self):
        r = self.client.get(reverse("destination_list"), {"q": "pokh"})
        self.assertContains(r, "Pokhara")
    def test_draft_detail_404(self):
        d = Destination.objects.get(name="Hidden")
        self.assertEqual(self.client.get(reverse("destination_detail", args=[d.pk])).status_code, 404)
