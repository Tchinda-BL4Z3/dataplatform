"""
URL configuration for config project.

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
from core.views import home, dashboard, delete_file, create_chart_view, landing_page, signup

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    
    # root: la Landing Page
    path('', landing_page, name='landing'),

    path('signup/', signup, name='signup'),
    
    # L'application est déplacée vers /app/
    path('app/', home, name='home'),
    path('app/analyze/<int:file_id>/', home, name='analyze_file'), 
    # ----------------------- # 
    
    path('dashboard/', dashboard, name='dashboard'),
    path('delete/<int:pk>/', delete_file, name='delete_file'),
    path('create-chart/', create_chart_view, name='create_chart'),
]