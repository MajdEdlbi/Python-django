from django.core import mail
from django.test import TestCase
from django.urls import reverse

from .models import Form

VALID = {
    "first_name": "Sara",
    "last_name": "Ali",
    "email": "sara@example.com",
    "date": "2026-01-15",
    "occupation": "student",
}


class ApplicationFormTests(TestCase):
    def test_form_page_loads(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Job Application Form")

    def test_valid_submission_saves_emails_and_redirects(self):
        response = self.client.post(reverse("index"), VALID, follow=True)
        self.assertRedirects(response, reverse("index"))
        self.assertEqual(Form.objects.count(), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["sara@example.com"])
        self.assertContains(response, "submitted successfully")

    def test_invalid_email_is_rejected(self):
        response = self.client.post(reverse("index"), {**VALID, "email": "not-an-email"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Form.objects.count(), 0)
        self.assertContains(response, "Please fix the errors")
