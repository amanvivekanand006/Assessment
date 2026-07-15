from django.urls import path
from .views import DisagreementAPIView

urlpatterns = [
    path(
        "disagreements/", DisagreementAPIView.as_view(), name="disagreements"),
]