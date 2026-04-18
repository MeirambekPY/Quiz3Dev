from rest_framework import serializers
from .models import Task, Project, Category
from django.contrib.auth.models import User

# Сериализатор для пользователя (используем его внутри других)
class UserShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']

# --- 1: Project Serializer ---
class ProjectModelSerializer(serializers.ModelSerializer):
    # Показываем имя владельца вместо ID (только для чтения)
    owner = UserShortSerializer(read_only=True)

    class Meta:
        model = Project
        fields = '__all__'

# --- 2: Task Serializer (Самый важный для тебя сейчас) ---
class TaskModelSerializer(serializers.ModelSerializer):
    # Делаем owner только для чтения, чтобы Django не ругался при создании
    # Мы будем назначать его автоматически в views.py
    owner = UserShortSerializer(read_only=True)
    
    # Можно добавить вывод названия проекта, а не только его ID
    project_name = serializers.CharField(source='project.name', read_only=True)

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'status', 'project', 'project_name', 'owner']

# --- 3: Category Serializer (Переделал в ModelSerializer для удобства) ---
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'