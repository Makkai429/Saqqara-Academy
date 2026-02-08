from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from website.models import Publication


class ViewTests(TestCase):

    def setUp(self):
        # users
        self.superuser = User.objects.create_superuser(
            username="admin", password="admin123"
        )

        self.normal_user = User.objects.create_user(username="user", password="user123")

        self.pub = Publication.objects.create(
            writer="Writer", title="Title", publisher="Publisher", year=2024
        )

    def test_register_get(self):
        response = self.client.get(reverse("register"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "userapp/register.html")

    def test_register_post_creates_user(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "newuser",
                "password1": "StrongPass123",
                "password2": "StrongPass123",
            },
        )

        self.assertRedirects(response, reverse("custom_login"))
        self.assertTrue(User.objects.filter(username="newuser").exists())

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("admin_dashboard"))
        self.assertEqual(response.status_code, 302)

    def test_dashboard_requires_superuser(self):
        self.client.login(username="user", password="user123")
        response = self.client.get(reverse("admin_dashboard"))
        self.assertEqual(response.status_code, 302)

    def test_dashboard_superuser_access(self):
        self.client.login(username="admin", password="admin123")
        response = self.client.get(reverse("admin_dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.pub.title)

    def test_login_get(self):
        response = self.client.get(reverse("custom_login"))
        self.assertEqual(response.status_code, 200)

    def test_login_wrong_credentials(self):
        response = self.client.post(
            reverse("custom_login"), {"username": "wrong", "password": "wrong"}
        )

        self.assertContains(response, "Incorrect username or password.")

    def test_login_redirect_normal_user(self):
        response = self.client.post(
            reverse("custom_login"), {"username": "user", "password": "user123"}
        )

        self.assertRedirects(response, reverse("index"))

    def test_login_redirect_admin(self):
        response = self.client.post(
            reverse("custom_login"), {"username": "admin", "password": "admin123"}
        )

        self.assertRedirects(response, reverse("admin_dashboard"))

    def test_publication_create_get(self):
        self.client.login(username="admin", password="admin123")
        response = self.client.get(reverse("publication_create"))
        self.assertEqual(response.status_code, 200)

    def test_publication_create_post(self):
        self.client.login(username="admin", password="admin123")

        response = self.client.post(
            reverse("publication_create"),
            {"writer": "New", "title": "Book", "publisher": "Pub", "year": 2025},
        )

        self.assertRedirects(response, reverse("admin_dashboard"))
        self.assertTrue(Publication.objects.filter(title="Book").exists())

    def test_publication_delete(self):
        self.client.login(username="admin", password="admin123")

        response = self.client.get(reverse("publication_delete", args=[self.pub.pk]))

        self.assertRedirects(response, reverse("admin_dashboard"))
        self.assertFalse(Publication.objects.filter(pk=self.pub.pk).exists())

    def test_publication_update_get(self):
        self.client.login(username="admin", password="admin123")

        response = self.client.get(reverse("publication_update", args=[self.pub.pk]))

        self.assertEqual(response.status_code, 200)

    def test_publication_update_post(self):
        self.client.login(username="admin", password="admin123")

        response = self.client.post(
            reverse("publication_update", args=[self.pub.pk]),
            {
                "writer": "Updated",
                "title": "UpdatedTitle",
                "publisher": "UpdatedPub",
                "year": 2030,
            },
        )

        self.pub.refresh_from_db()

        self.assertEqual(self.pub.title, "UpdatedTitle")
        self.assertRedirects(response, reverse("admin_dashboard"))
