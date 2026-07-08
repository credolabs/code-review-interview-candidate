from django.urls import path

from . import views

urlpatterns = [
    path("todos/", views.todos_collection),
    path("todos/reorder/", views.todos_reorder),
    path("todos/<int:pk>/", views.todo_detail),
]
