from django.urls import path
from .views import firstApp,model_create,model_detail,model_update,model_delete,picture_create,picture_all

app_name = 'FirstApp'
urlpatterns = [
    path('',firstApp, name='firstApp' ),
    path('<int:pk>/',model_detail, name='model_detail' ),
    path('model_create/',model_create, name='model_create'),
    path('picture_create/',picture_create, name='model_create'),
    path('picture_all/',picture_all, name='picture_all' ),
    path('<int:pk>/model_update/',model_update, name='model_update' ),
    path('<int:pk>/model_delete/',model_delete, name='model_delete' ),
]