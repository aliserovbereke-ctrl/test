from rest_framework.generics import (
    ListAPIView, CreateAPIView, RetrieveAPIView, 
    UpdateAPIView, DestroyAPIView
)
from apps.base.models import Todo
from apps.base.serializer import (
    TodoCreateSerializer, TodoUpdateSerializer, 
    TodoListSerializer, TodoDetailSerializer
)

class TodoListAPIView(ListAPIView):
    queryset = Todo.objects.filter(deleted_at__isnull=True)
    serializer_class = TodoListSerializer

class TodoCreateAPIView(CreateAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoCreateSerializer

class TodoDetailAPIView(RetrieveAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoDetailSerializer

class TodoUpdateAPIView(UpdateAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoUpdateSerializer

class TodoDeleteAPIView(DestroyAPIView):
    queryset = Todo.objects.all()
