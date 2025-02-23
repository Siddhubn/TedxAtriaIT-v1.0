from django.urls import path
from .views import seat_selection

urlpatterns = [
    path('', seat_selection, name='seat_selection'),
]
