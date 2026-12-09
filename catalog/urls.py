from django.urls import path
from django.views.generic import TemplateView
from . import views

urlpatterns = [
    path("resources/", views.resource_list, name="resource_list"),
    path("resources/csr/", TemplateView.as_view(template_name="catalog/csr.html"), name="resource_csr"),
]