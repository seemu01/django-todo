# tasks/admin.py

from django.contrib import admin
from .models import Todo, Tag

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'completed', 'priority', 'due_date', 'created_at')
    list_filter = ('completed', 'priority', 'tags')
    search_fields = ('title', 'description')
    autocomplete_fields = ('user',)
