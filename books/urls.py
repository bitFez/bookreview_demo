from django.urls import path

from .views import *

app_name = "books"
urlpatterns = [
    path('', home, name='homepage'),
    path('book/<id>', book_detail, name='book_detail'),
]
