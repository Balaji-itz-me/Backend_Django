from django.urls import path
from . import views

urlpatterns = [
    path("hello/",views.HelloView),
    path('hello/<slug:username>',views.HelloView),
    path('createProduct/',views.createProduct)
]