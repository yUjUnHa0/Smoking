from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('cigarettes/', views.cigarette_list, name='cigarette_list'),
    path('cigarettes/create/', views.cigarette_create, name='cigarette_create'),
    path('cigarettes/<int:pk>/edit/', views.cigarette_update, name='cigarette_update'),
    path('cigarettes/<int:pk>/delete/', views.cigarette_delete, name='cigarette_delete'),
]