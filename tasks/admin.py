from django.contrib import admin
from .models import Task

class TaskAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'user', 'priority', 'status', 'created_at']
    list_filter = ['status', 'priority', 'user']
    search_fields = ['title', 'description']
    ordering = ['-created_at']

admin.site.register(Task, TaskAdmin)