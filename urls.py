from django.urls import path
from .views import *

urlpatterns = [

    path('', dashboard, name='dashboard'),

    path('register/', register, name='register'),

    path('login/', userlogin, name='login'),

    path('logout/', userlogout, name='logout'),

    path('add/', addtransaction, name='addtransaction'),

    path('edit/<int:id>/', edittransaction, name='edittransaction'),

    path('delete/<int:id>/',deletetransaction, name='deletetransaction'),

    path('profile/', profile, name='profile'),

]