from django.urls import path
from .views import *
app_name="entreprises"
urlpatterns = [
   path('create/',EntrepriseCreateView.as_view(), name='create'),
]