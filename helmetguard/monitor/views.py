from django.shortcuts import render

def camera(request):
    return render(request, "monitor/camera.html")
