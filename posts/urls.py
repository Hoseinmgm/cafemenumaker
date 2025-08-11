from django.urls import path
from .views import SexyMenu

urlpatterns = [
    path('<str:pk>/', SexyMenu.as_view(), name='MenuItemList'),
]
