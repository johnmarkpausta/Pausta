from django.urls import path
from . import views

urlpatterns = [
    # Search page
    path('search/', views.search_view, name='search_view'),

    # Admin dashboard and user management
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/archive/<int:user_id>/', views.archive_user, name='archive_user'),
    path('dashboard/restore/<int:user_id>/', views.restore_user, name='restore_user'),
]

