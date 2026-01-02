from django.urls import path
from . import views

urlpatterns = [

    # Public pages
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('courses/', views.courses, name='courses'),
    path('courses/<int:id>/', views.course_detail, name='course_detail'),
    path('contact/', views.contact, name='contact'),
    # Blog
    path('blogs/', views.blog_list, name='blog_list'),
    path('blogs/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('events/', views.events, name='events'),

    # Booking
    path('book-class/', views.book_class, name='book_class'),
    path('booking/add/', views.add_booking, name='add_booking'),
    path('bookings/', views.booking_list, name='booking_list'),
    path('booking/delete/<int:booking_id>/', views.delete_booking, name='delete_booking'),

    # Parent dashboard
    path('parent/dashboard/', views.parent_dashboard, name='parent_dashboard'),
    path('parent/edit-profile/', views.edit_parent_profile, name='edit_parent_profile'),

    # Students
    path('students/', views.student_list, name='student_list'),
    path('student/add/', views.add_student, name='add_student'),
    path('student/edit/<int:student_id>/', views.edit_student, name='edit_student'),
    path('student/delete/<int:student_id>/', views.delete_student, name='delete_student'),

    # Child profile & progress
    path('child/<int:student_id>/', views.child_profile, name='child_profile'),
    path('progress/<int:student_id>/', views.progress_tracker, name='progress_tracker'),

    # Quiz
    path('quizzes/', views.quiz_page, name='quiz_page'),
    path('quiz/result/', views.quiz_result, name='quiz_result'),
    path('quiz/<str:quiz_type>/', views.quiz_play, name='quiz_play'),
    path('child/<int:student_id>/clear-quizzes/', views.clear_quiz_history, name='clear_quiz_history'),


    # Notifications
    path('notifications/', views.notifications, name='notifications'),

    # Admin
    path('admin/overview/', views.admin_overview, name='admin_overview'),
]
