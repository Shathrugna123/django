from django.shortcuts import render
from django.http import HttpResponse, request

def home (request):
    if request.method == 'GET':
        return HttpResponse("u send get request")
    elif request.method == 'POST':
        return HttpResponse("u send post request")
    return HttpResponse("HOME")

def index (request):
    
    return render(request,'students/profile.html')

def student_list (request):
    context={

        'name':'dhiru',
    }
    return render(request,'students/student_list.html',context)

def student_result (request):
    return render(request,'students/results.html')

def request_check (request):
    if request.method =='GET':
        return render(request,'students/request_check.html')
    elif request.method =='POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')
        return HttpResponse(f"Name: {name}, Age: {age}, Email: {email}")
def pass_fail (request):
    context={
        'name' :'dhiru',
        'marks' : 20,
    }
    return render(request,'students/pass.html',context)
