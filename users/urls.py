from django.urls import path
from .views import register, login, logout, delete_me

urlpatterns = [
    path('register/', register),
    path('login/', login),
    path('logout/', logout),
    path('me/delete/', delete_me),
]