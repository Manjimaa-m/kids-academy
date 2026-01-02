from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


# Create your models here.
# ------------------------------
# Parent Model
# ------------------------------
class Parent(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    address = models.TextField()

    def _str_(self):
        return self.user.first_name


# ------------------------------
# Student Model
# ------------------------------
class Student(models.Model):
    parent = models.ForeignKey(Parent, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    grade = models.CharField(max_length=20)

    def _str_(self):
        return self.name


# ------------------------------
# Instructor Model
# ------------------------------
class Instructor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    qualification = models.CharField(max_length=200)
    experience = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)

    def _str_(self):
        return self.user.first_name


# ------------------------------
# Course Model
# ------------------------------
class Course(models.Model):
    title = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    age_group = models.CharField(max_length=20)
    mode = models.CharField(max_length=20)  # Online / Offline
    duration = models.CharField(max_length=20)
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE)
    syllabus = models.TextField(blank=True, null=True)


    def _str_(self):
        return self.title


# ------------------------------
# Booking Model
# ------------------------------
class Booking(models.Model):
    parent = models.ForeignKey(Parent, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    mode = models.CharField(
        max_length=20,
        choices=[('Online', 'Online'), ('Offline', 'Offline')],
        default='Online'
    )
    date = models.DateField(default=timezone.now)
    time = models.TimeField(default=timezone.now)

    booking_date = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Approved', 'Approved'),
            ('Rejected', 'Rejected')
        ],
        default='Pending'
    )

    def __str__(self):
        return f"{self.parent.user.first_name} - {self.course.title}"


# ------------------------------
# Quiz Model
# ------------------------------
class Quiz(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    questions = models.TextField()  # JSON / Text format
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.title
    
class QuizQuestion(models.Model):
    QUIZ_TYPE_CHOICES = [
        ('dance', 'Dance'),
        ('music', 'Music'),
        ('coding', 'Coding'),
        ('craft', 'Craft'),
        ('drawing', 'Drawing'),
    ]
    question = models.CharField(max_length=255)
    option1 = models.CharField(max_length=100)
    option2 = models.CharField(max_length=100)
    option3 = models.CharField(max_length=100)
    correct_answer = models.CharField(max_length=100)
    quiz_type = models.CharField(
        max_length=20,
        choices=QUIZ_TYPE_CHOICES,
        blank=True,
        null=True
    )

    def __str__(self):
        return self.question


class QuizResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    quiz_type = models.CharField(max_length=20,blank=True,null=True)
    score = models.IntegerField(default=0)
    completed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.quiz_type} - {self.score}"


# ------------------------------
# Event Model
# ------------------------------
class Event(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=200)

    def _str_(self):
        return self.title


# ------------------------------
# Notification Model
# ------------------------------
class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def _str_(self):
        return f"Notification for {self.user.username}"
    


class Blog(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    short_description = models.TextField()
    content = models.TextField()
    image = models.ImageField(upload_to='blogs/', blank=True, null=True)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=True)

    def __str__(self):
        return self.title

