from django.test import TestCase
from django.urls import reverse
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

class HomeTest(TestCase):
    def setUp(self):
        self.url = reverse('home')
        self.login_url = reverse(settings.LOGIN_URL)
        self.template = 'base.html'
        self.user = User.objects.create_user(username='fdsfsd', password='123', email='test@gmail.com')

    def next_url(self, url):
        return f"{self.login_url}?next={url}"

    def test_user_not_authenticated(self):
        self.user.delete()
        response = self.client.get(self.url)
        expected_url = self.next_url(self.url)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, expected_url)

    def test_template(self):
        self.client.force_login(self.user)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, self.template)