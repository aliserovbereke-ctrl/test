from rest_framework import serializers
from django.utils import timezone
from apps.base.models import Todo

class TodoListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = ['id', 'title', 'description', 'is_done', 'priority', 'due_date', 'created_at', 'updated_at', 'deleted_at']

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Title must be at least 3 characters long.")
        return value

    def validate_due_date(self, value):
        if value and value < timezone.now():
            raise serializers.ValidationError("Date mustn't be in the past.")
        return value

    def validate_priority(self, value):
        valid_priorities = [choice[0] for choice in Todo.Priority.choices]
        if value not in valid_priorities:
            raise serializers.ValidationError("Priority is not valid")
        return value

class TodoCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = ['title', 'description', 'is_done', 'priority', 'due_date']

class TodoUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = ['title', 'description', 'is_done', 'priority', 'due_date']

class TodoDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = ['id', 'title', 'description', 'is_done', 'priority', 'due_date', 'created_at', 'updated_at']