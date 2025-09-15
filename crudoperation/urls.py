"""
URL configuration for crudoperation project.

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
from django.urls import path
from testApp.views import CompanyView,CompanyDetailView,CompanyDeleteView,CompanyCreateView,CompanyUpdateView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',CompanyView.as_view(),name='home'),
    path('companay/<int:pk>/',CompanyDetailView.as_view(),name='details'),
    path('company/add/',CompanyCreateView.as_view(),name='company_add'),
    path('company/<int:pk>/edit/',CompanyUpdateView.as_view(),name='company_edit'),
    path('company/<int:pk>/delete/',CompanyDeleteView.as_view(),name='company_delete'),
    path('create',CompanyCreateView.as_view(),name='company_add'),
    

]
