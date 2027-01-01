"""Automated tests for Sujan Chaudhary's Django portfolio."""

from django.test import Client, TestCase
from django.urls import reverse

from .models import ContactMessage


class PortfolioViewsTestCase(TestCase):
    def setUp(self):
        self.client = Client()

    def test_home_page_renders_core_sections(self):
        response = self.client.get(reverse('portfolio:home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'portfolio/index.html')

        for expected in [
            'Sujan Chaudhary',
            'HELLO, I&#x27;M',
            'Getting to Know Me',
            'My Technical Skills',
            'Things I\'ve Built',
            'CSIT Planner Hub',
            'Bank Management System',
            'Python Calculator',
            'AI Search Algorithms',
            'Best UI/UX Design',
            'Tokha Municipality',
            'Asian School of Management and Technology',
            'Rehdon College',
            'Let\'s Build Something Together',
            'suzzancdy26@gmail.com',
            'https://github.com/Suzzancdy26',
            'csrfmiddlewaretoken',
        ]:
            self.assertContains(response, expected)
        self.assertNotContains(response, 'LinkedIn')

    def test_robots_txt(self):
        response = self.client.get(reverse('portfolio:robots_txt'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('User-agent: *', response.content.decode('utf-8'))

    def test_classic_post_valid_contact_message_saves_and_redirects(self):
        payload = {
            'full_name': 'Aarav Sharma',
            'email': 'aarav@example.com',
            'subject': 'Internship Opportunity',
            'message': 'Hello Sujan, we loved your UI/UX work at Hackathon 2025.',
        }
        response = self.client.post(reverse('portfolio:home'), data=payload)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response['Location'].endswith('#contact'))
        self.assertEqual(ContactMessage.objects.count(), 1)
        saved = ContactMessage.objects.first()
        self.assertEqual(saved.full_name, 'Aarav Sharma')
        self.assertEqual(saved.email, 'aarav@example.com')

    def test_classic_post_invalid_email_rejected(self):
        payload = {
            'full_name': 'Test User',
            'email': 'not-an-email',
            'subject': 'Hello',
            'message': 'Testing invalid email handling cleanly.',
        }
        response = self.client.post(reverse('portfolio:home'), data=payload)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(ContactMessage.objects.count(), 0)
        self.assertContains(response, 'valid email address', status_code=400)

    def test_ajax_contact_submit_valid(self):
        payload = {
            'full_name': 'Priya Thapa',
            'email': 'PRIYA@Example.com',
            'subject': 'Project Collaboration',
            'message': 'Would love to collaborate on CSIT Planner Hub improvements!',
        }
        response = self.client.post(reverse('portfolio:contact_submit'), data=payload)
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertTrue(data['ok'])
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.first().email, 'priya@example.com')

    def test_ajax_contact_submit_invalid_fields(self):
        response = self.client.post(
            reverse('portfolio:contact_submit'),
            data={
                'full_name': 'A',
                'email': 'bad',
                'subject': 'Hi',
                'message': 'Short',
            },
        )
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertFalse(data['ok'])
        self.assertIn('full_name', data['errors'])
        self.assertIn('email', data['errors'])
        self.assertIn('subject', data['errors'])
        self.assertIn('message', data['errors'])
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_honeypot_blocks_spam_submission(self):
        response = self.client.post(
            reverse('portfolio:contact_submit'),
            data={
                'full_name': 'Spam Bot',
                'email': 'bot@example.com',
                'subject': 'Buy now',
                'message': 'Automated spam message attempting submission.',
                'website': 'https://spam.invalid',
            },
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_contact_submit_requires_post(self):
        response = self.client.get(reverse('portfolio:contact_submit'))
        self.assertEqual(response.status_code, 405)
