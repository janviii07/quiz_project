from django.contrib import admin
from .models import Topic, Question, Choice, Result

admin.site.register(Topic)
admin.site.register(Question)
admin.site.register(Choice)
admin.site.register(Result)
