from django.shortcuts import render

from .demo_data import DEMO_RESOURCES


def resource_list(request):
    return render(request, "catalog/resources.html", {"resources": DEMO_RESOURCES})