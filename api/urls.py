from django.urls import path

from .views import EchoDemoView, ResourceDemoView

urlpatterns = [
    path("demo/resources/", ResourceDemoView.as_view()),
    path("demo/echo/", EchoDemoView.as_view()),
]