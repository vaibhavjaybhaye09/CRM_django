from django.urls import path
from .views import *

urlpatterns =[
    path('', home ,name='home'),
    path('register/',register_user, name='register'),
    path('logout/', logout_user, name='logout'),
    path('create/', create , name='create'),
    path('delete/<int:pk>/', delete, name='delete'),
    path('update/<int:pk>/', update, name='update'),
]