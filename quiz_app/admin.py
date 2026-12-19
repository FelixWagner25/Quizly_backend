from django.contrib import admin
from .models import Question, Quiz


class QuestionAdmin(admin.ModelAdmin):
    list_display = ['title', 'options', 'answer', 'created_at', 'updated_at']
    list_filter = ['title', 'created_at', 'updated_at']


class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'description',
                    'video_url', 'created_at', 'updated_at']
    list_filter = ['title', 'video_url', 'created_at', 'updated_at']


admin.site.register(Question, QuestionAdmin)
admin.site.register(Quiz, QuizAdmin)
