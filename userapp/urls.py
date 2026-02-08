from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns=[
    path('register/', views.UserRegisterView.as_view(), name='register'),
    path('login/', views.custom_login, name='custom_login'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('publication/add/', views.publication_create, name='publication_create'),
    path('publication/<int:pk>/delete/', views.publication_delete, name='publication_delete'),
    path('publication/<int:pk>/edit/', views.publication_update, name='publication_update'),
    path('logout/', auth_views.LogoutView.as_view(next_page='index'), name='logout'),

]