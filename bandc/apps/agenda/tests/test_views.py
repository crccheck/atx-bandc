from django.test import TestCase
from django.urls import reverse


class MeetingDetailTests(TestCase):
    def test_get_object_invalid_date_returns_404(self) -> None:
        url = reverse(
            "meeting_detail",
            kwargs={"bandc_slug": "some-bandc", "date": "2022-02-31"},
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)
