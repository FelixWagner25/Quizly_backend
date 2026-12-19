from rest_framework_simplejwt.tokens import RefreshToken
from auth_app.models import User


def create_test_user(username):
    return User.objects.create_user(username=username, password='asdasd')


def login_test_user(self, test_user):
    self.client.logout()
    self.token = RefreshToken.for_user(test_user).access_token
    self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.token}')


def logout_test_user(self):
    self.client.logout()
