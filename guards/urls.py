from django.urls import path
from . import views

urlpatterns = [
    path('guards/', views.guard_list, name='guard_list'),
    path('guards/add/', views.add_guard, name='add_guard'),
    path('guards/edit/<int:guard_id>/', views.edit_guard, name='edit_guard'),
    path('guards/delete/<int:guard_id>/', views.delete_guard, name='delete_guard'),
    path('checkin/', views.check_in, name='check_in'),
    path('checkout/', views.check_out, name='check_out'),
    path('attendance/', views.attendance_list, name='attendance_list'),
]
