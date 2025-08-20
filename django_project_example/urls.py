from django.urls import path
from ai_mail.api import api

urlpatterns = [
    # ... autres routes ...
    path("api/", api.urls),  # Endpoints Ninja sous /api/
]