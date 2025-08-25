from django.shortcuts import render
from datetime import datetime

def home(request):
    tasks = ["Study Django", "Build a Project", "Practice CSS", "Finish Homework"]
    context = {
        "username": "Mahmoud",
        "tasks": tasks,
        "today": datetime.now(),
    }
    return render(request, "todo/home.html", context)
