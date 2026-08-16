from django.urls import path
from myapp.views import index,check,getProduct 
from django.contrib import admin
urlpatterns = [
    path('admin/', admin.site.urls), 
    path('',index),
    path('home',check),
    path('getproduct',getProduct)
]
