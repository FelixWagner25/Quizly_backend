from rest_framework import serializers
from ..models import Question, Quiz


class QuestionBaseSerializer(serializers.ModelSerializer):
    question_title = serializers.CharField(source='title')
    question_options = serializers.ListField(source='options')

    class Meta:
        model = Question
        fields = ['question_title', 'question_options', 'answer']


class QuestionPostSerializer(QuestionBaseSerializer):
    class Meta:
        model = Question
        fields = ['question_title', 'question_options',
                  'answer', 'created_at', 'updated_at']


class QuizBaseSerializer(serializers.ModelSerializer):
    questions = QuestionBaseSerializer(many=True, read_only=True)

    class Meta:
        model = Quiz
        fields = ['title', 'description', 'created_at',
                  'updated_at', 'video_url', 'questions']
        read_only_fields = ['created_at',
                            'updated_at', 'video_url', 'questions']


class QuizPostSerializer(QuizBaseSerializer):
    url = serializers.URLField(write_only=True)
    questions = QuestionPostSerializer(many=True)

    class Meta:
        model = Quiz
        fields = ['title', 'description', 'created_at',
                  'updated_at', 'video_url', 'questions', 'url']
        read_only_fields = ['created_at',
                            'updated_at', 'video_url', 'questions']
