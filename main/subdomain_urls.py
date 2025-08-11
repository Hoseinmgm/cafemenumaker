from django.urls import path, include
from posts.views import SexyMenu

urlpatterns = [
    path('', SexyMenu.as_view(), name='subdomain_menuitem_list'),
    path('accounts/', include('accounts.urls')),
]
