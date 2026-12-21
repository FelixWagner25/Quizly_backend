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


class LoginTest(APITestCase):
    url = reverse('login')

    def setUp(self):
        self.user_1 = create_test_user('user1', email='user1@test.de')
        self.client = APIClient()

    def test_login_200(self):
        response = self.client.post(
            self.url, data={'username': 'user1', 'password': 'asdasd'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.data, {'detail': 'Logged in successfully!', 'user': {
                            'id': self.user_1.id, 'username': self.user_1.username, 'email': self.user_1.email}})

    def test_login_401(self):
        response = self.client.post(
            self.url, data={'username': 'user1', 'password': 'asdasdttt'})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
