from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from utilities.test_utilities import create_test_user


class RegistrationTest(APITestCase):
    url = reverse('register')

    def setUp(self):
        self.user_1 = create_test_user('user1', email='user1@test.de')
        self.client = APIClient()

    def test_register_201(self):
        response = self.client.post(self.url, data={
                                    'username': 'testUser', 'password': 'asdasd', 'confirmed_password': 'asdasd', 'email': 'test@email.de'})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(
            response.data, {'detail': 'User created successfully!'})

    def test_register_username_used_400(self):
        response = self.client.post(self.url, data={
                                    'username': 'user1', 'password': 'asdasd', 'confirmed_password': 'asdasd', 'email': 'test@email.de'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_register_email_used_400(self):
        response = self.client.post(self.url, data={
                                    'username': 'user2', 'password': 'asdasd', 'confirmed_password': 'asdasd', 'email': 'user1@test.de'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
