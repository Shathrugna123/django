from django.shortcuts import render , redirect
from django.http import HttpResponse, request
from django.contrib.auth.decorators import login_required

from students.models import Student
from .forms import StudentForm

from django.contrib.auth.models import User
from django.contrib.auth import login, logout
from django.contrib.auth import authenticate

from django.views import View

from django.views.generic import TemplateView

@login_required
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

def home(request):
    return render(request,'students/home.html')

def about(request):
    return render(request,'students/about.html')

def contact(request):
    return render(request,'students/contact.html')

def student_register(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            Student.objects.create(
                name=form.cleaned_data["name"],
                age=form.cleaned_data["age"],
                email=form.cleaned_data["email"]
            )
            return redirect("student_register")

    else:
        form = StudentForm()

    return render(request, "students/register.html", {
        "form": form
    })
## see this 
def register(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'students/register.html', {
                'error': 'Username already exists!'
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('register')

    return render(request, 'students/register.html')

def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        return render(request, 'students/login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'students/login.html')

def user_logout(request):
    logout(request)
    return HttpResponse("You are logged out")


class TestView(View):
    def get (self, request):
        return HttpResponse("MY first Class-Based View")

class AboutView(TemplateView):
    template_name = 'students/about.html'


from django.views.generic import ListView

class StudentListView(ListView):
    model = Student
    template_name = 'students/student_cbv_list.html'
    context_object_name = 'students'


from django.views.generic import DetailView

class StudentDetailView(DetailView):
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'

from django.views.generic import CreateView

class StudentCreateView(CreateView):
    model = Student
    fields = ['name', 'age', 'email']
    template_name = 'students/student_create.html'
    success_url = '/students/students-cbv/'

from django.views.generic import UpdateView

class StudentUpdateView(UpdateView):
    model = Student
    fields = ['name', 'age', 'email']
    template_name = 'students/student_update.html'
    success_url = '/students/students-cbv/'

from django.views.generic import DeleteView

class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = '/students/students-cbv/'