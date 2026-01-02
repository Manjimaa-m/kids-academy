from django import forms
from .models import Student, Booking, Parent, QuizQuestion
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm

# SIGNUP FORM
class SignupForm(forms.ModelForm):
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email']

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get('password1') != cleaned_data.get('password2'):
            raise forms.ValidationError("Passwords do not match")
        return cleaned_data


# LOGIN FORM
class LoginForm(AuthenticationForm):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

# STUDENT FORM
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age']

# BOOKING FORM
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['student', 'course']

# PARENT PROFILE FORM
class ParentForm(forms.ModelForm):
    class Meta:
        model = Parent
        fields = ['phone', 'address']

class QuizAnswerForm(forms.Form):
    """
    Generic form to handle quiz answers
    """

    def __init__(self, *args, **kwargs):
        questions = kwargs.pop('questions')
        super().__init__(*args, **kwargs)

        for question in questions:
            self.fields[str(question.id)] = forms.ChoiceField(
                label=question.question,
                choices=[
                    (question.option1, question.option1),
                    (question.option2, question.option2),
                    (question.option3, question.option3),
                ],
                widget=forms.RadioSelect,
                required=True
            )