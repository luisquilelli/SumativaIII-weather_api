from django.test import TestCase

# Create your tests here.
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import CityTemperature

class CityTemperatureAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='123456')
        self.city = CityTemperature.objects.create(city='Zaragoza', temperature=25.5)

    def test_list_temperatures(self):
        """Probar que la lista de temperaturas responde correctamente (GET público)"""
        response = self.client.get('/api/temperatures/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_temperature_requires_auth(self):
        """Probar que no se puede crear temperatura sin autenticación"""
        data = {'city': 'Madrid', 'temperature': 22.5}
        response = self.client.post('/api/temperatures/', data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_temperature_authenticated(self):
        """Probar creación con autenticación por token"""
        self.client.force_authenticate(user=self.user)
        data = {'city': 'Barcelona', 'temperature': 23.8}
        response = self.client.post('/api/temperatures/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)