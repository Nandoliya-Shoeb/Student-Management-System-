from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_student, name='add_student'),
    path('view/', views.view_students, name='view_students'),
    path('edit/<int:id>/', views.edit_student, name='edit_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
    path('deleted/', views.view_deleted_students, name='view_deleted_students'),
    path('permanent-delete/<int:id>/', views.permanent_delete_student, name='permanent_delete_student'),
]

