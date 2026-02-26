from django.urls import path
from .views import home_page, books, cars, person

urlpatterns = [
    path('', home_page, name='home_page'),
    path('cars/', cars, name='cars'),
    path('books', books, name='books'),
    path('person', person, name='person'),

]