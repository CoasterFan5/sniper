from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from accounts.models import UserProfile
from .models import Friendship


class FriendRequestsPageTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="current-user", password="password")
        self.sender = User.objects.create_user(username="sender", password="password")
        self.recipient = User.objects.create_user(username="recipient", password="password")
        self.user_profile = UserProfile.objects.create(user=self.user)
        self.sender_profile = UserProfile.objects.create(user=self.sender)
        self.recipient_profile = UserProfile.objects.create(user=self.recipient)
        self.client.force_login(self.user)

    def test_friend_search_links_to_friend_requests(self):
        response = self.client.get(reverse("friends:search"))

        self.assertContains(
            response,
            f'href="{reverse("friends:friend_requests")}"',
        )
        self.assertEqual(
            self.client.get(reverse("friends:friend_requests")).status_code,
            200,
        )

    def test_pending_request_actions_render_with_namespaced_urls(self):
        received = Friendship.objects.create(
            from_user=self.sender_profile,
            to_user=self.user_profile,
        )
        sent = Friendship.objects.create(
            from_user=self.user_profile,
            to_user=self.recipient_profile,
        )

        response = self.client.get(reverse("friends:friend_requests"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            f'action="{reverse("friends:respond_to_request", args=[received.id])}"',
        )
        self.assertContains(
            response,
            f'action="{reverse("friends:cancel_request", args=[sent.id])}"',
        )

    def test_accepting_friend_request_updates_its_status(self):
        friendship = Friendship.objects.create(
            from_user=self.sender_profile,
            to_user=self.user_profile,
        )

        response = self.client.post(
            reverse("friends:respond_to_request", args=[friendship.id]),
            {"action": "accept"},
        )

        self.assertRedirects(response, reverse("friends:friend_requests"))
        friendship.refresh_from_db()
        self.assertEqual(friendship.status, Friendship.ACCEPTED)

    def test_declining_friend_request_updates_its_status(self):
        friendship = Friendship.objects.create(
            from_user=self.sender_profile,
            to_user=self.user_profile,
        )

        response = self.client.post(
            reverse("friends:respond_to_request", args=[friendship.id]),
            {"action": "decline"},
        )

        self.assertRedirects(response, reverse("friends:friend_requests"))
        friendship.refresh_from_db()
        self.assertEqual(friendship.status, Friendship.DECLINED)
