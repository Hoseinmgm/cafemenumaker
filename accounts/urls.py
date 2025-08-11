from django.urls import path
from .views import UserRegisterView, UserLoginView, UserLogoutView, CreateCafe, EditCafeList, CreateMenuItem, EditMenuItemList, Cafe

urlpatterns = [
    path('register/', UserRegisterView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
    path('new-cafe/', CreateCafe.as_view(), name='createcafe'),
    path('menuitem/', CreateMenuItem.as_view(), name='menuitem'),
    path('edit-cafe-list/', EditCafeList.as_view(), name='EditCafeList'),
    path('edit-menu-list/<pk>/', EditMenuItemList.as_view(),
         name='EditMenuItemList'),
]
