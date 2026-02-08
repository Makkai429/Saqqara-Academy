from django.urls import path
from . import views

urlpatterns = [
    path('', views.introduction_page, name='index'),
    path('whatisit/', views.whatisit_page, name='whatisit'),
    path('necropolis/', views.necropolis_page, name='necropolis'),
    path('history/', views.history_page, name='history'),
    path('publications/', views.publications_page, name='publications'),
    path('comments_page/', views.comments_page, name='comments_page'),
]