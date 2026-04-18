from rest_framework import generics, viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Task, Project, Category
from .serializers import (
    TaskModelSerializer, 
    ProjectModelSerializer, 
    CategorySerializer
)

# --- 1. ViewSets (Самый продвинутый способ) ---
# Это заменяет сразу List, Create, Retrieve, Update, Delete для Проектов
class ProjectViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ProjectModelSerializer

    def get_queryset(self):
        # Пользователь видит только свои проекты
        return Project.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        # Автоматически назначаем владельца при создании
        serializer.save(owner=self.request.user)


# --- 2. Class-Based Views (Для задач) ---
class TaskListCreateView(generics.ListCreateAPIView):
    """Просмотр всех задач и создание новой"""
    permission_classes = [IsAuthenticated]
    serializer_class = TaskModelSerializer

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        # Вот здесь мы решаем твою проблему с 400 Bad Request
        # owner берется из токена, а не из тела запроса
        serializer.save(owner=self.request.user)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Просмотр, изменение и удаление конкретной задачи"""
    permission_classes = [IsAuthenticated]
    serializer_class = TaskModelSerializer

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)


# --- 3. Функциональные вью (Оставим для категорий, если нужно) ---
from rest_framework.decorators import api_view, permission_classes

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def category_list(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)