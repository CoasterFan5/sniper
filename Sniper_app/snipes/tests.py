from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from accounts.models import UserProfile


class UserSearchTests(TestCase):
    def setUp(self):
        user = User.objects.create_user(username="searcher", password="password")
        self.client.force_login(user)

        for index in range(25):
            profile_user = User.objects.create_user(
                username=f"search-limit-{index:02d}", password="password"
            )
            UserProfile.objects.create(user=profile_user)

    def test_user_search_shows_at_most_20_profiles(self):
        for params in ({"u": "search-limit"}, {}):
            with self.subTest(params=params):
                response = self.client.get(reverse("search"), params)

                self.assertEqual(len(response.context["items"]), 20)
