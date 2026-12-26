from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from .models import Project, Sample


class SampleTests(TestCase):
    def setUp(self):
        self.project = Project.objects.create(name="Demo")
        Sample.objects.create(code="S-001", project=self.project)
        self.api = APIClient()

    def test_list_page_shows_sample(self):
        self.assertContains(self.client.get(reverse("sample-list")), "S-001")

    def test_api_is_readable_without_login(self):
        response = self.api.get("/api/samples/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]["status"], "received")

    def test_api_write_requires_login(self):
        data = {"code": "S-002", "project": self.project.pk}
        self.assertEqual(self.api.post("/api/samples/", data).status_code, 403)
        self.api.force_authenticate(get_user_model().objects.create_user("demo"))
        self.assertEqual(self.api.post("/api/samples/", data).status_code, 201)
