from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from utilities.test_utilities import create_test_user, login_test_user, logout_test_user
from quiz_app.models import Quiz


class QuizTest(APITestCase):
    def setUp(self):
        self.user_1 = create_test_user('User 1')
        self.client = APIClient()
        self.quiz_1 = Quiz.objects.create(
            title='Quiz 1', owner=self.user_1, description='Description 1', video_url='abcd.de')

    def test_retrieve_200(self):
        url = reverse('quiz-detail', kwargs={'id': 1})
        login_test_user(self, self.user_1)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
