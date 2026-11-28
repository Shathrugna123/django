from django.urls import path
from . import views
urlpatterns = [
    path('profile/', views.index, name='index'),
    path('list/', views.index, name='index'),
    path('results/', views.index, name='index'),
]