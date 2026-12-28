from django.urls import path
from .views import (
    student_create,
    student_delete,
    student_detail,
    student_list,
    student_patch,
    student_put,
)

urlpatterns = [
    path('students/', student_list, name='student-list'),
    path('students/create/', student_create, name='student-create'),
    path('students/<int:pk>/', student_detail, name='student-detail'),
    path('students/<int:pk>/put/', student_put, name='student-put'),
    path('students/<int:pk>/patch/', student_patch, name='student-patch'),
    path('students/<int:pk>/delete/', student_delete, name='student-delete'),
]