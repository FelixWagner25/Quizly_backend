from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from utilities.test_utilities import create_test_user, create_test_quiz, login_test_user, logout_test_user
from .api.serializers import QuizBaseSerializer


class QuizTest(APITestCase):
    def setUp(self):
        self.user_1 = create_test_user('User 1')
        self.user_2 = create_test_user('User 2')
        self.quiz_1 = create_test_quiz('Quiz 1', self.user_1)
        self.quiz_2 = create_test_quiz('Quiz 2', self.user_2)
        self.quiz_3 = create_test_quiz('Quiz 3', self.user_1)
        self.client = APIClient()

    def test_retrieve_200(self):
        url = reverse('quizzes-detail', kwargs={'id': self.quiz_1.id})
        login_test_user(self, self.user_1)
        response = self.client.get(url)
        expected_data = QuizBaseSerializer(self.quiz_1).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_retrieve_401(self):
        logout_test_user(self)
        url = reverse('quizzes-detail', kwargs={'id': self.quiz_1.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_retrieve_403(self):
        url = reverse('quizzes-detail', kwargs={'id': self.quiz_2.id})
        login_test_user(self, self.user_1)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_retrieve_404(self):
        not_found_id = 1024
        url = reverse('quizzes-detail', kwargs={'id': not_found_id})
        login_test_user(self, self.user_1)
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_patch_200(self):
        url = reverse('quizzes-detail', kwargs={'id': self.quiz_1.id})
        login_test_user(self, self.user_1)
        response = self.client.patch(url, data={
                                     'title': 'Partially Updated Title', 'description': 'Partially Updated Description'})
        expected_data = QuizBaseSerializer(self.quiz_1).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Partially Updated Title')
        self.assertEqual(response.data.keys(), expected_data.keys())

    def test_patch_400(self):
        url = reverse('quizzes-detail', kwargs={'id': self.quiz_1.id})
        login_test_user(self, self.user_1)
        response = self.client.patch(url, data={
                                     'title': None, 'description': 'Partially Updated Description'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_patch_401(self):
        logout_test_user(self)
        url = reverse('quizzes-detail', kwargs={'id': self.quiz_1.id})
        response = self.client.patch(url, data={
                                     'title': 'Partially Updated Title', 'description': 'Partially Updated Description'})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_patch_403(self):
        url = reverse('quizzes-detail', kwargs={'id': self.quiz_2.id})
        login_test_user(self, self.user_1)
        response = self.client.patch(url, data={
                                     'title': 'Partially Updated Title', 'description': 'Partially Updated Description'})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_patch_404(self):
        not_found_id = 1024
        url = reverse('quizzes-detail', kwargs={'id': not_found_id})
        login_test_user(self, self.user_1)
        response = self.client.patch(url, data={
                                     'title': 'Partially Updated Title', 'description': 'Partially Updated Description'})
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_204(self):
        url = reverse('quizzes-detail', kwargs={'id': self.quiz_1.id})
        login_test_user(self, self.user_1)
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_delete_401(self):
        logout_test_user(self)
        url = reverse('quizzes-detail', kwargs={'id': self.quiz_1.id})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_delete_403(self):
        url = reverse('quizzes-detail', kwargs={'id': self.quiz_2.id})
        login_test_user(self, self.user_1)
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_delete_404(self):
        not_found_id = 1024
        url = reverse('quizzes-detail', kwargs={'id': not_found_id})
        login_test_user(self, self.user_1)
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_list_200(self):
        url = reverse('quizzes-list')
        login_test_user(self, self.user_1)
        response = self.client.get(url)
        expected_data = [QuizBaseSerializer(
            self.quiz_1).data, QuizBaseSerializer(self.quiz_3).data]
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected_data)

    def test_list_401(self):
        logout_test_user(self)
        url = reverse('quizzes-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    # NOT IMPLEMENTED YET
    # def test_post_201(self):
    #     url = reverse('quizzes-list')
    #     login_test_user(self, self.user_1)
    #     response = self.client.post(
    #         url, data={'url': 'https://www.youtube.com/watch?v=example'})
    #     self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    #     self.assertEqual(response['video_url'], 'https://www.youtube.com/watch?v=example')

    def test_post_401(self):
        logout_test_user(self)
        url = reverse('quizzes-list')
        response = self.client.get(
            url, data={'url': 'https://www.youtube.com/watch?v=example'})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
