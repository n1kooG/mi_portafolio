from django.shortcuts import render
from django.utils import timezone

# Diccionario de proyectos
projects_v = [
    {"title": "Proyecto A", "description": "Desarrollo web con Django", "in_progress": True, "image": "img1.jpg"},
    {"title": "Proyecto B", "description": "Aplicación móvil con Flutter", "in_progress": True, "image": "img2.jpg"},
    {"title": "Proyecto C", "description": "Análisis de datos con Python", "in_progress": True, "image": "img3.jpg"},
]

def home(request):
    hour = timezone.localtime().hour
    if 6 <= hour < 12:
        greeting = "Buenos días"
    elif 12 <= hour < 20:
        greeting = "Buenas tardes"
    else:
        greeting = "Buenas noches"
    return render(request, "portfolio/home.html", {"greeting": greeting})

def projects(request):
    in_progress = [p for p in projects_v if p["in_progress"]]
    return render(request, "portfolio/projects.html", {"projects": in_progress})

def contact(request):
    return render(request, "portfolio/contact.html")
