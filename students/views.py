from django.shortcuts import render
from django.http import HttpResponse

def home (request):
    return HttpResponse("HOME")

def index (request):
    return HttpResponse("VIEW PROFILE ")

def student_list (request):
    return HttpResponse("the student list")

def student_result (request):
    return HttpResponse("student result")