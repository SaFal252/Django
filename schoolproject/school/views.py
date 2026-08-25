from urllib import request

from django.shortcuts import render
from .models import HR, student, Teacher, Book
from django.shortcuts import redirect
from .forms import HRform, UserRegistrationForm, playerform
from django.shortcuts import get_object_or_404,redirect
from .forms import UserRegistrationForm


def home(request):
    students = student.objects.all()
    return render(request, "home.html", {"students": students})


def teacher(request):
    teachers = Teacher.objects.all()
    return render(request, "teacher.html", {"teachers": teachers})


def student_detail(request, id):
    student_obj = student.objects.get(id=id)
    return render(request, "student_detail.html", {"student": student_obj})


def add_student(request):

    if request.method == "POST":

        
        name = request.POST.get("name")
        age = request.POST.get("age")
        email = request.POST.get("email")
        address = request.POST.get("address")
        teacher_id = request.POST.get("teacher")
        print("Teacher ID:", teacher_id)

       
        teacher = Teacher.objects.get(id=teacher_id)

        
        student.objects.create(
            name=name,
            age=age,
            email=email,
            address=address,
            teacher=teacher
        )

        print("Student Saved!")
        return redirect("home")

   
    teachers = Teacher.objects.all()

    return render(request, "add_student.html", {"teachers": teachers})

def add_hr(request):
    if request.method == "POST":
        form = HRform(request.POST)
        if form.is_valid():
            form.save()        
    else:
        form = HRform()
    return render(request, "add_hr.html", {"form": form})

def edit_hr(request, id):
    hr_obj = get_object_or_404(HR, id=id)
    if request.method == "POST":
        form = HRform(request.POST, instance=hr_obj)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = HRform(instance=hr_obj)
    return render(request, "edit_hr.html", {"form": form})

def delete_hr(request, id):
    hr_obj = get_object_or_404(HR, id=id)

    if request.method == "POST":
        hr_obj.delete()
        return redirect("home")

    return render(request, "delete_hr.html", {"hr": hr_obj})

def player(request):
    if request.method == "POST":
        form = playerform(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            print("Player Name:", name)
            return redirect("home")  
    else:
        form = playerform()
    

    return render(request, "player.html", {"form": form})

def user_register(request):

    if request.method == "POST":

        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            print("VALID")
            print(form.cleaned_data)
        else:
            print("NOT VALID")
            print(form.errors)

    else:
        form = UserRegistrationForm()

    return render(request, "user_register.html", {"form": form})