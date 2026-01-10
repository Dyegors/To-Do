from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_test, name="login_test"),
]
