from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            "name",
            "age",
            "gender",
            "admission_grade",
            "scholarship_holder",
            "tuition_up_to_date",
            "debtor",
            "first_sem_approved",
            "first_sem_grade",
            "second_sem_approved",
            "second_sem_grade",
            "second_sem_evaluations",
        ]
