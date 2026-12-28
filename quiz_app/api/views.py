from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from utilities.quiz_utilities import generate_quiz
from ..models import Quiz
from .permissions import IsQuizOwner
from .serializers import QuizBaseSerializer, QuizPostSerializer


class QuizViewSet(viewsets.ModelViewSet):
    """Provides quiz list, create, retrieve, update and destroy APIs."""

    lookup_url_kwarg = 'id'

    def get_queryset(self):
        """Returns required queryset depending on the HTTP method."""
        if self.action == 'list':
            return Quiz.objects.filter(owner=self.request.user)
        return Quiz.objects.all()

    def get_permissions(self):
        """Returns required permission classes depending on the HTTP method."""
        if self.action in ['retrieve', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAuthenticated, IsQuizOwner]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def get_serializer_class(self):
        """Returns required serializer depending on the HTTP method."""
        if self.action == 'create':
            return QuizPostSerializer
        else:
            return QuizBaseSerializer

    def perform_create(self, serializer):
        """Saves quiz instance to database and saves current user to quiz owner attribute."""
        video_url = serializer.validated_data['video_url']
        quiz = generate_quiz(video_url)

        quiz_instance = serializer.save(title=quiz['title'], owner=self.request.user,
                                        description=quiz['description'])

        for quest in quiz['questions']:
            quiz_instance.questions.create(
                title=quest['question_title'], options=quest['question_options'], answer=quest['answer'])
