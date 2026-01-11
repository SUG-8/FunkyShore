"""
URL configuration for newProj project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from app1 import views

urlpatterns = [
    
    path('admin/', admin.site.urls),

    #HOMEPAGE AND NON LOGGED USERS
    path('', views.homepage, name='homepage'),  
    path('create/', views.create_booking, name='create_booking'),
    path('faq/', views.faq, name='faq'),
    path('log_in', views.log_in, name='log_in'),
    path('sign_up', views.sign_up, name = 'sign_up'),

    #LOGGED USERS
    path('member/', views.member, name='member'),
    path('book_logged/', views.book_logged, name='book_logged'),
    path('bookings/upcoming/', views.upcoming_bookings, name='upcoming_bookings'),
    path('bookings/past/', views.past_bookings, name='past_bookings'),
    path('bookings/edit/<booking_id>/', views.edit_booking, name='edit_booking'),
    path('delete/<booking_id>', views.delete,name='delete'),
    path('viewAll/', views.viewAll, name ='viewAll'),



    

]
