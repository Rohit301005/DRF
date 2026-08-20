from django.shortcuts import render
from django.http import HttpResponse


def students(request):
    # return HttpResponse("Hello")
    student = {
        "id" : 1, "name" : "Rohit", "Class" : "CS",
    }
    return HttpResponse(student["name"])
