from django.shortcuts import render
from django.http import JsonResponse


# Homepage
def home(request):
    return render(request, 'home.html')


# API Health Check
def health(request):

    return JsonResponse({
        "status": "ok",
        "message": "API is working"
    })