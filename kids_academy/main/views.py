from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import (
    Parent, Student, Course, Instructor,
    Booking, Quiz, Event, Notification, QuizQuestion, QuizResult ,Blog
)
from .forms import StudentForm, BookingForm, ParentForm, QuizAnswerForm, SignupForm, LoginForm


# SIGNUP VIEW
def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password1']
            )

            # Create Parent profile automatically
            Parent.objects.create(user=user)

            return redirect('login')
    else:
        form = SignupForm()

    return render(request, 'signup.html', {'form': form})


# LOGIN VIEW
def login_view(request):
    form = LoginForm(request, data=request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect('parent_dashboard')

    return render(request, 'login.html', {'form': form})


# LOGOUT VIEW
@login_required
def logout_view(request):
    logout(request)
    return redirect('home')


# Create your views here.
def home(request):
    courses = Course.objects.all()[:6]
    return render(request, 'home.html', {'courses': courses})

def about(request):
    return render(request, 'about.html')

def courses(request):
    course_list = Course.objects.all()
    return render(request, 'courses.html', {'courses': course_list})

def course_detail(request, id):
    course = get_object_or_404(Course, id=id)
    return render(request, 'course_detail.html', {'course': course})

def contact(request):
    if request.method == 'POST':
        messages.success(request, "Thanks for contacting us! We’ll get back to you soon.")
        return redirect('contact')

    return render(request, 'contact.html')


def blog_list(request):
    blogs = Blog.objects.filter(is_published=True).order_by('-created_at')
    return render(request, 'blog_list.html', {'blogs': blogs})


def blog_detail(request, slug):
    blog = get_object_or_404(Blog, slug=slug, is_published=True)
    return render(request, 'blog_detail.html', {'blog': blog})


@login_required
def book_class(request):
    parent, created = Parent.objects.get_or_create(user=request.user)

    selected_course_id = request.GET.get('course_id')
    selected_course = None

    if selected_course_id:
        selected_course = Course.objects.filter(id=selected_course_id).first()

    if request.method == 'POST':
        student_id = request.POST.get('student')
        course_id = request.POST.get('course') or selected_course_id
        mode = request.POST.get('mode')
        date = request.POST.get('date')
        time = request.POST.get('time')

        if not all([student_id, course_id, mode, date, time]):
            messages.error(request, "Please fill all fields.")
            return redirect('book_class')

        student = Student.objects.get(id=student_id, parent=parent)
        course = Course.objects.get(id=course_id)

        Booking.objects.create(
            parent=parent,
            student=student,
            course=course,
            mode=mode,
            date=date,
            time=time,
            status='Pending'
        )

        messages.success(request, "Class booked successfully!")
        return redirect('parent_dashboard')

    students = Student.objects.filter(parent=parent)
    courses = Course.objects.all()

    return render(request, 'book_class.html', {
        'students': students,
        'courses': courses,
        'selected_course': selected_course
    })



@login_required
def add_booking(request):
    parent, _ = Parent.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.parent = parent
            booking.status = 'Pending'
            booking.save()

            messages.success(request, "Booking added successfully")
            return redirect('booking_list')
    else:
        form = BookingForm()

    return render(request, 'booking_form.html', {'form': form})


@login_required
def booking_list(request):
    parent = get_object_or_404(Parent, user=request.user)
    bookings = Booking.objects.filter(parent=parent)

    return render(request, 'booking_list.html', {
        'bookings': bookings
    })


@login_required
def delete_booking(request, booking_id):
    parent = Parent.objects.filter(user=request.user).first()

    if not parent:
        messages.error(request, "Parent profile not found.")
        return redirect('parent_dashboard')

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        parent=parent
    )

    booking.delete()
    messages.success(request, "Booking deleted successfully.")
    return redirect('booking_list')



@login_required
def parent_dashboard(request):
    parent = Parent.objects.filter(user=request.user).first()
    if not parent:
        return redirect('home')

    students = Student.objects.filter(parent=parent)
    bookings = Booking.objects.filter(parent=parent)
    quiz_results = QuizResult.objects.filter(user=request.user).order_by('-id')[:5]

    return render(request, 'parent_dashboard.html', {
        'parent': parent,
        'students': students,
        'bookings': bookings,
        'quiz_results': quiz_results,
    })


@login_required
def edit_parent_profile(request):
    parent = Parent.objects.get(user=request.user)

    form = ParentForm(request.POST or None, instance=parent)
    if form.is_valid():
        form.save()
        return redirect('parent_dashboard')

    return render(request, 'edit_profile.html', {'form': form})

@login_required
def child_profile(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    quizzes = QuizResult.objects.filter(
        user=student.parent.user
    )

    return render(request, 'child_profile.html', {
        'student': student,
        'quizzes': quizzes
    })

@login_required
def progress_tracker(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    quiz_results = QuizResult.objects.filter(user=request.user)

    return render(request, 'progress.html', {
        'student': student,
        'quiz_results': quiz_results
    })


@login_required
def quiz_page(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quiz_games.html', {'quizzes': quizzes})

@login_required
def quiz_play(request, quiz_type):

    # ✅ Allow only valid quiz types
    VALID_QUIZ_TYPES = ['dance', 'music', 'coding', 'craft', 'drawing']
    if quiz_type not in VALID_QUIZ_TYPES:
        return redirect('quiz_home')

    questions = QuizQuestion.objects.filter(quiz_type=quiz_type)
    total_questions = questions.count()

    # ✅ Safety: no questions case
    if not questions.exists():
        return render(request, 'quiz_play.html', {
            'error': 'No questions available for this quiz.',
            'quiz_type': quiz_type
        })

    if request.method == 'POST':
        form = QuizAnswerForm(request.POST, questions=questions)

        if form.is_valid():
            correct_count = 0

            for question in questions:
                selected = form.cleaned_data.get(str(question.id))
                if selected == question.correct_answer:
                    correct_count += 1

            score = correct_count * 10

            # ✅ Save quiz result
            QuizResult.objects.create(
                user=request.user,
                quiz_type=quiz_type,
                score=score
            )

            # ✅ Store details for result page
            request.session['correct_count'] = correct_count
            request.session['total_questions'] = total_questions

            return redirect('quiz_result')
    else:
        form = QuizAnswerForm(questions=questions)

    return render(request, 'quiz_play.html', {
        'form': form,
        'quiz_type': quiz_type
    })

@login_required
def quiz_result(request):
    result = QuizResult.objects.filter(user=request.user).last()

    correct_count = request.session.get('correct_count', 0)
    total_questions = request.session.get('total_questions', 0)

    wrong_count = total_questions - correct_count
    max_score = total_questions * 10

    return render(request, 'quiz_result.html', {
        'result': result,
        'correct_count': correct_count,
        'wrong_count': wrong_count,
        'total_questions': total_questions,
        'max_score': max_score,
    })

@login_required
def clear_quiz_history(request, student_id):
    student = Student.objects.get(id=student_id)

    # Only delete quizzes for this child's parent
    QuizResult.objects.filter(
        user=student.parent.user
    ).delete()

    return redirect('child_profile', student_id=student_id)


def events(request):
    event_list = Event.objects.all()
    return render(request, 'events.html', {'events': event_list})

@login_required
def notifications(request):
    notes = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'notifications.html', {
        'notifications': notes
    })


@login_required
def add_student(request):
    parent = Parent.objects.get(user=request.user)

    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.parent = parent
            student.save()
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(request, 'add_student.html', {'form': form})

@login_required
def student_list(request):
    parent = Parent.objects.get(user=request.user)
    students = Student.objects.filter(parent=parent)
    return render(request, 'student_list.html', {'students': students})

@login_required
def edit_student(request, student_id):
    parent = Parent.objects.get(user=request.user)
    student = get_object_or_404(Student, id=student_id, parent=parent)

    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'edit_student.html', {'form': form})


@login_required
def delete_student(request, student_id):
    parent = Parent.objects.get(user=request.user)
    student = get_object_or_404(Student, id=student_id, parent=parent)
    student.delete()
    return redirect('student_list')


@login_required
def admin_overview(request):
    return render(request, 'admin/overview.html')
