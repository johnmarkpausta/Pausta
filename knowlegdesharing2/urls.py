"""
URL configuration for knowlegdesharing2 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from ml_model import views as ml_views

urlpatterns = [
    # Django admin
    path('admin/', admin.site.urls),

    # Home page
    path('', ml_views.home_view, name='home'),

    # Auth pages
    path('login/', ml_views.login_view, name='login'),
    path('register/', ml_views.register_view, name='register'),
    path('logout/', ml_views.logout_view, name='logout'),

    # Include all URLs from ml_model app (dashboard, archive/restore, search)
    path('', include('ml_model.urls')),
]

