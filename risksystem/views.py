from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm
from django.shortcuts import render, redirect, get_object_or_404
from collections import Counter
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.contrib.auth.decorators import login_required



def login_view(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("index")

        return render(
            request,
            "risksystem/login.html",
            {
                "message": "Invalid username or password."
            }
        )

    return render(
        request,
        "risksystem/login.html"
    )
    
def logout_view(request):

    logout(request)

    return redirect("index")

def register(request):

    if request.method == "POST":

        username = request.POST["username"]
        email = request.POST["email"]

        password = request.POST["password"]
        confirmation = request.POST["confirmation"]

        if password != confirmation:

            return render(
                request,
                "risksystem/register.html",
                {
                    "message": "Passwords must match."
                }
            )

        try:

            user = User.objects.create_user(
                username,
                email,
                password
            )

            user.save()

        except IntegrityError:

            return render(
                request,
                "risksystem/register.html",
                {
                    "message": "Username already taken."
                }
            )

        login(request, user)

        return redirect("index")

    return render(
        request,
        "risksystem/register.html"
    )

def index(request):
    return render(request, "risksystem/index.html")

@login_required
def students(request):

    all_students = Student.objects.all()

    return render(request, "risksystem/students.html", {"students": all_students})

@login_required
def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("students")

    else:
        form = StudentForm()

    return render(request, "risksystem/add_student.html", {"form": form})

@login_required
def edit_student(request, student_id):

    student = get_object_or_404(
        Student,
        pk=student_id
    )

    if request.method == "POST":

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()
            return redirect("students")

    else:

        form = StudentForm(
            instance=student
        )

    return render(
        request,
        "risksystem/edit_student.html",
        {
            "form": form,
            "student": student
        }
    )
    
    
@login_required   
def delete_student(request, student_id):

    student = get_object_or_404(
        Student,
        pk=student_id
    )

    student.delete()

    return redirect("students")

import joblib
import pandas as pd
from .models import Student, Prediction


@login_required
def predict_student(request, student_id):

    student = Student.objects.get(pk=student_id)

    model = joblib.load(
        "machine_learning/risk_model.pkl"
    )

    data = pd.DataFrame([{
        "Age at enrollment": student.age,
        "Admission grade": student.admission_grade,
        "Debtor": int(student.debtor),
        "Tuition fees up to date": int(student.tuition_up_to_date),
        "Scholarship holder": int(student.scholarship_holder),
        "Curricular units 1st sem (approved)": student.first_sem_approved,
        "Curricular units 1st sem (grade)": student.first_sem_grade,
        "Curricular units 2nd sem (approved)": student.second_sem_approved,
        "Curricular units 2nd sem (grade)": student.second_sem_grade,
        "Curricular units 2nd sem (evaluations)": student.second_sem_evaluations
    }])

    prediction = model.predict(data)[0]

    probability = max(
        model.predict_proba(data)[0]
    ) * 100

    Prediction.objects.create(
        student=student,
        risk_level=prediction,
        probability=probability
    )

    return render(
        request,
        "risksystem/prediction_result.html",
        {
            "student": student,
            "prediction": prediction,
            "probability": round(probability, 2)
        }
    )
    
def dashboard(request):

    predictions = Prediction.objects.all()

    counts = Counter(
        predictions.values_list(
            "risk_level",
            flat=True
        )
    )

    return render(
        request,
        "risksystem/dashboard.html",
        {
            "graduate": counts.get("Graduate", 0),
            "dropout": counts.get("Dropout", 0),
            "enrolled": counts.get("Enrolled", 0),
        }
    )
  
  
@login_required  
def prediction_history(request):

    predictions = Prediction.objects.all().order_by(
        "-created_at"
    )

    return render(
        request,
        "risksystem/predictions.html",
        {
            "predictions": predictions
        }
    )