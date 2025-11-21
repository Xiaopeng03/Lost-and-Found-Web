from django.urls import path
from .views import signin,signup
app_name = 'User_manage'

urlpatterns = [
    path('signup/',signup, name='signup'),
    path('signin/',signin, name='signin'),
]