from rest_framework_simplejwt.tokens import RefreshToken
from auth_app.models import User
from quiz_app.models import Question, Quiz


def create_test_user(username, email='username@test.de'):
    """Creates test user with passed username and optionally passed email."""
    return User.objects.create_user(username=username, password='asdasd', email=email)


def login_test_user(self, test_user):
    """Logges in DRF's API test client with simple JSON Web Token Authentication."""
    self.client.logout()
    self.token = RefreshToken.for_user(test_user).access_token
    self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.token}')


def logout_test_user(self):
    """Logges out DRF's API test client."""
    self.client.logout()


def create_test_question(title, quiz, options=['Option A', 'Option B', 'Option C', 'Option D'], answer='Option A'):
    """Returns question object with passes title and quiz and optionally passed options and answer attributes."""
    return Question.objects.create(title=title, options=options, answer=answer, quiz=quiz)


def create_test_quiz(title, owner, description='blank', video_url='abcde.de'):
    """Creates Quiz object with passed title and owner and optionally passed description and video url attributes."""
    quiz = Quiz.objects.create(
        title=title, owner=owner, description=description, video_url=video_url)
    question_1 = create_test_question('Quest 1', quiz=quiz)
    question_2 = create_test_question('Quest 2', quiz=quiz)
    return quiz
