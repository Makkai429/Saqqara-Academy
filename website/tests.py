from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from website.models import Publication, Comment


class WebsiteViewsTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="user", password="user123")

        self.pub1 = Publication.objects.create(
            writer="Writer1", title="Title1", publisher="Pub1", year=2024
        )
        self.pub2 = Publication.objects.create(
            writer="Writer2", title="Title2", publisher="Pub2", year=2025
        )

        self.comment = Comment.objects.create(user=self.user, text="Test comment")

    def test_introduction_page(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "website/index.html")

    def test_whatisit_page(self):
        response = self.client.get(reverse("whatisit"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "website/whatisit.html")

    def test_necropolis_page(self):
        response = self.client.get(reverse("necropolis"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "website/necropolis.html")

    def test_history_page(self):
        response = self.client.get(reverse("history"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "website/history.html")

    def test_publications_page_get(self):
        response = self.client.get(reverse("publications"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "website/publications.html")
        self.assertIn("page_obj", response.context)
        self.assertIn("publications", response.context)
        self.assertEqual(list(response.context["publications"]), [self.pub1, self.pub2])

    def test_comments_page_login_required(self):
        response = self.client.get(reverse("comments_page"))
        self.assertEqual(response.status_code, 302)

    def test_comments_page_get(self):
        self.client.login(username="user", password="user123")
        response = self.client.get(reverse("comments_page"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "website/comments_page.html")
        self.assertIn("form", response.context)
        self.assertIn("comments", response.context)
        self.assertIn(self.comment, response.context["comments"])

    def test_comments_page_post_valid(self):
        self.client.login(username="user", password="user123")
        response = self.client.post(
            reverse("comments_page"), {"text": "Another comment"}
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Comment.objects.filter(text="Another comment").exists())

    def test_comments_page_post_invalid(self):
        self.client.login(username="user", password="user123")
        response = self.client.post(reverse("comments_page"), {"text": ""})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Comment.objects.filter(text="").exists())
