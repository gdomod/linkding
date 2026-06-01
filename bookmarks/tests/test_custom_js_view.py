from django.test import TestCase
from django.urls import reverse

from bookmarks.tests.helpers import BookmarkFactoryMixin


class CustomJsViewTestCase(TestCase, BookmarkFactoryMixin):
    def setUp(self) -> None:
        user = self.get_or_create_test_user()
        self.client.force_login(user)

    def test_with_empty_js(self):
        response = self.client.get(reverse("linkding:custom_js"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/javascript")
        self.assertEqual(response.content.decode(), "")

    def test_with_custom_js(self):
        js = "console.log('custom js');"
        self.user.profile.custom_js = js
        self.user.profile.save()

        response = self.client.get(reverse("linkding:custom_js"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/javascript")
        self.assertEqual(response.content.decode(), js)
