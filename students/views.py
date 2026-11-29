from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse

def home (request):
    if request.method == 'GET':
        return HttpResponse("u send get request")
    elif request.method == 'POST':
        return HttpResponse("u send post request")
    return HttpResponse("HOME")

def index (request):
    return HttpResponse("VIEW PROFILE ")

def student_list (request):
    return HttpResponse("the student list")

def student_result (request):
    return HttpResponse("student result")

@csrf_exempt

def request_check (request):
    if request.method == 'GET':
        return HttpResponse('''
<h1>Student Register</h1>
<form method = "POST">
<Input type="text"
name ="student_name"
placeholder ="enter ur name">
<br>
<Input type="text"
name ="student_age"
placeholder ="enter ur age">
<br>
<Input "
name = student_mail
type="mail"
placeholder ="enter mail">


<button> submit</button>
</form>
 ''')
    
    elif request.method == 'POST':
        name = request.POST.get('student_name')
        age = request.POST.get('student_age')
        email = request.POST.get('student_mail')
        return HttpResponse(f"HELLO {name}, you are {age} years old and mail id {email}.")
    return HttpResponse("request check")