from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from utilities.test_utilities import create_test_user, login_test_user, logout_test_user
from quiz_app.models import Quiz
from .api.serializers import QuizBaseSerializer


class QuizTest(APITestCase):
    def setUp(self):
        self.user_1 = create_test_user('User 1')
        self.user_2 = create_test_user('User 2')
        self.quiz_1 = Quiz.objects.create(
            title='Quiz 1', owner=self.user_1, description='Description 1', video_url='abcd.de')
        self.quiz_2 = Quiz.objects.create(
            title='Quiz 2', owner=self.user_2, description='Description 2', video_url='efgh.de')
        self.client = APIClient()

    def test_retrieve_200(self):
        url = reverse('quiz-detail', kwargs={'id': self.quiz_1.id})
        login_test_user(self, self.user_1)
        response = self.client.get(url)
        expected_data = QuizBaseSerializer(self.quiz_1).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_retrieve_401(self):
        logout_test_user(self)
        url = reverse('quiz-detail', kwargs={'id': self.quiz_1.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_retrieve_403(self):
        url = reverse('quiz-detail', kwargs={'id': self.quiz_2.id})
        login_test_user(self, self.user_1)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_retrieve_404(self):
        not_found_id = 1024
        url = reverse('quiz-detail', kwargs={'id': not_found_id})
        login_test_user(self, self.user_1)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
