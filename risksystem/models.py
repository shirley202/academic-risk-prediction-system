from django.db import models


class Student(models.Model):

    GENDER_CHOICES = [("M", "Male"), ("F", "Female")]

    name = models.CharField(max_length=100)

    age = models.IntegerField()

    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)

    admission_grade = models.FloatField()

    scholarship_holder = models.BooleanField(default=False)

    tuition_up_to_date = models.BooleanField(default=True)

    debtor = models.BooleanField(default=False)

    first_sem_approved = models.IntegerField()

    first_sem_grade = models.FloatField()

    second_sem_approved = models.IntegerField()

    second_sem_grade = models.FloatField()

    second_sem_evaluations = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Prediction(models.Model):

    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    risk_level = models.CharField(max_length=20)

    probability = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.risk_level}"
