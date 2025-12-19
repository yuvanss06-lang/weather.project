from django.test import TestCase
from django.urls import reverse

class WeatherViewsTests(TestCase):
    def test_index_renders(self):
        resp = self.client.get(reverse('weather:index'))
        self.assertEqual(resp.status_code, 200)
        self.assertTemplateUsed(resp, 'weather/index.html')
