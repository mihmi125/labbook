from django.shortcuts import render


def resource_list(request):
    resources = [
        {"id": 1, "name": "FortiGate 60E", "category": "Võrguseade", "location": "Ruum 421"},
        {"id": 2, "name": "Cisco ISR", "category": "Võrguseade", "location": "Ruum 403"},
        {"id": 3, "name": "Projektor", "category": "Esitlustehnika", "location": "Ruum 421"},
        {"id": 4, "name": "Ubiquiti EdgeSwitch 48 Lite", "category": "Võrguseade", "location": "Ruum 403"},
    ]
    return render(request, "catalog/resources.html", {"resources": resources})