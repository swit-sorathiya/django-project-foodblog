"""
URL configuration for webblog project.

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
from blog.views import index,header,footer,menu,about,contact,blog,login,register,logout,blogdata
from django.urls import path

urlpatterns=[
path('admin/',admin.site.urls),

path('',register,name='register'),
path('login/',login,name='login'),
path('index',index,name='index'),
path('header/',header,name='header'),
path('footer/',footer,name='footer'),
path('menu/',menu,name='menu'),
path('about/',about,name='about'),
path('contact/',contact,name='contact'),
path('blog/',blog,name='blog'),
path('logout/', logout, name="logout"),
path('blogdata/', blogdata, name='blogdata'),
# path('images/',Food , name='Food'),
]

