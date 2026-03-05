from django.urls import path
from apps.base.views import (
    TodoListAPIView, TodoCreateAPIView, TodoDetailAPIView,
    TodoUpdateAPIView, TodoDeleteAPIView
)

urlpatterns = [
    path('todos/', TodoListAPIView.as_view(), name='todo-list'),
    path('todos/create/', TodoCreateAPIView.as_view(), name='todo-create'),
    path('todos/<int:pk>/', TodoDetailAPIView.as_view(), name='todo-detail'),
    path('todos/<int:pk>/update/', TodoUpdateAPIView.as_view(), name='todo-update'),
    path('todos/<int:pk>/delete/', TodoDeleteAPIView.as_view(), name='todo-delete'),
]