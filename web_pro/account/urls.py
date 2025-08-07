from django.urls import path
from store.views import home
from account.views import user_login, user_register, user_logout

urlpatterns = [
    path('', home, name='home'),  # Home page
    path('login/', user_login, name='user_login'),  # Login
    path('register/', user_register, name='user_register'),  # Register
    path('logout/', user_logout, name='user_logout'),  # Logout
]

