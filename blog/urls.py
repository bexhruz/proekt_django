from django.urls import path
from . import views

urlpatterns = [
    path('', views.asosiy_sahifa, name='asosiy_sahifa'),
    path('post/<int:post_id>/', views.post_sahifasi, name='post_sahifasi'),
    path('royxatdan-otish/', views.royxatdan_otish, name='royxatdan_otish'),
    path('kirish/', views.kirish, name='kirish'),
    path('chiqish/', views.chiqish, name='chiqish'),
    path('post-qoshish/', views.post_qoshish, name='post_qoshish'),
]
