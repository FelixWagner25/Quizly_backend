from rest_framework_simplejwt.tokens import RefreshToken
from auth_app.models import User
from quiz_app.models import Question, Quiz


def create_test_user(username, email='username@test.de'):
    return User.objects.create_user(username=username, password='asdasd', email=email)


def login_test_user(self, test_user):
    self.client.logout()
    self.token = RefreshToken.for_user(test_user).access_token
    self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.token}')


def logout_test_user(self):
    self.client.logout()


def create_test_question(title, quiz, options=['Option A', 'Option B', 'Option C', 'Option D'], answer='Option A'):
    return Question.objects.create(title=title, options=options, answer=answer, quiz=quiz)


def create_test_quiz(title, owner, description='blank', video_url='abcde.de'):
    quiz = Quiz.objects.create(
        title=title, owner=owner, description=description, video_url=video_url)
    question_1 = create_test_question('Quest 1', quiz=quiz)
    question_2 = create_test_question('Quest 2', quiz=quiz)
    return quiz
