from rest_framework import serializers
from ..models import Question, Quiz


class QuestionBaseSerializer(serializers.ModelSerializer):
    """Serializes question data for question detail information in quiz viewset."""

    question_title = serializers.CharField(source='title')
    question_options = serializers.ListField(source='options')

    class Meta:
        model = Question
        fields = ['id', 'question_title', 'question_options', 'answer']


class QuestionPostSerializer(QuestionBaseSerializer):
    """Serializes question data for the question information in the post quiz endpoint."""

    class Meta:
        model = Question
        fields = ['id', 'question_title', 'question_options',
                  'answer', 'created_at', 'updated_at']


class QuizBaseSerializer(serializers.ModelSerializer):
    """Serializes quiz data for the quiz model viewset."""

    questions = QuestionBaseSerializer(many=True, read_only=True)

    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'created_at',
                  'updated_at', 'video_url', 'questions']
        read_only_fields = ['created_at',
                            'updated_at', 'video_url', 'questions']


class QuizPostSerializer(QuizBaseSerializer):
    """Serializes quiz data for the post quiz endpoint. """

    url = serializers.URLField(source='video_url', write_only=True)
    questions = QuestionPostSerializer(read_only=True, many=True)

    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'created_at',
                  'updated_at', 'video_url', 'questions', 'url']
        read_only_fields = ['title', 'description', 'created_at',
                            'updated_at', 'video_url', 'questions']
