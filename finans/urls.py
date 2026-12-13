from django.urls import path
from .views import *
urlpatterns = [
    path('show_profile/',profile_show_api_view),
    path('create_profile/',profile_create_api_view),
]
