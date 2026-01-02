from django.contrib import admin
from .models import Parent, Student, Instructor, Course, Booking, Quiz, Event, Notification, QuizQuestion, QuizResult, Blog

# Register your models here.
admin.site.register(Parent)
admin.site.register(Student)
admin.site.register(Instructor)
admin.site.register(Course)
admin.site.register(Booking)
admin.site.register(Quiz)
admin.site.register(Event)
admin.site.register(Notification)
admin.site.register(QuizQuestion)
admin.site.register(QuizResult)
admin.site.register(Blog)