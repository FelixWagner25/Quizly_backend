from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from ..models import Quiz
from .permissions import IsQuizOwner


class QuizViewSet(viewsets.ModelViewSet):
    lookup_url_kwarg = 'id'

    def get_queryset(self):
        return Quiz.objects.filter(owner=self.request.user)

    def get_permissions(self):
        if self.action in ['retrieve', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAuthenticated, IsQuizOwner]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
