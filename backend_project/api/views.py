from rest_framework import generics, viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Task, Project, Category
from .serializers import (
    TaskModelSerializer, 
    ProjectModelSerializer, 
    CategorySerializer
)


class ProjectViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ProjectModelSerializer

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class TaskListCreateView(generics.ListCreateAPIView):
    """Просмотр всех задач и создание новой"""
    permission_classes = [IsAuthenticated]
    serializer_class = TaskModelSerializer

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    """View, edit, and delete a specific task"""
    permission_classes = [IsAuthenticated]
    serializer_class = TaskModelSerializer

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)


from rest_framework.decorators import api_view, permission_classes

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def category_list(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)