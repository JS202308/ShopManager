from django.urls import path
from . import views



app_name = 'products'  

urlpatterns = [
    path('', views.product_list, name='product_list'),          
    path('add-images/<slug:slug>/', views.add_product_images, name='add_product_images'),
    path('add/', views.Product_create, name='add_product'),
    path('add_category/', views.category_create, name='add_category'),
    path('<slug:slug>/', views.product_detail, name='product_detail'),
    path('<slug:slug>/delete/', views.product_delete, name='product_delete'),
]