from django.urls import path

from . import views
 

urlpatterns = [
    path("", views.index, name="index"),
    path("sign_up/", views.sign_up, name="sign_up"),
    path("login/", views.sign_in, name="login"),
    path('add-address/', views.add_address, name='add_address'),
    path('logout/', views.log_out, name='logout'),
]