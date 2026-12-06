from django_ckeditor_5.widgets import CKEditor5Widget
from django import forms
from django.utils import timezone

from .models import Post, Visit


VISIT_CHOICES = [
    ('', 'Select a time...'),
    ("8:00 AM", "8:00 AM"),
    ("8:30 AM", "8:30 AM"),
    ("9:00 AM", "9:00 AM"),
    ("9:30 AM", "9:30 AM"),
    ("10:00 AM", "10:00 AM"),
    ("10:30 AM", "10:30 AM"),
    ("11:00 AM", "11:00 AM"),
    ("11:30 AM", "11:30 AM"),
    ("12:00 PM", "12:00 PM"),
    ("12:30 PM", "12:30 PM"),
    ("1:00 PM", "1:00 PM"),
    ("1:30 PM", "1:30 PM"),
    ("2:00 PM", "2:00 PM"),
    ("2:30 PM", "2:30 PM"),
    ("3:00 PM", "3:00 PM"),
    ("3:30 PM", "3:30 PM"),
    ("4:00 PM", "4:00 PM"),
    ("4:30 PM", "4:30 PM"),
    ("5:00 PM", "5:00 PM"),
    ("5:30 PM", "5:30 PM"),
    ("6:00 PM", "6:00 PM"),
    ("6:30 PM", "6:30 PM"),
    ("7:00 PM", "7:00 PM"),
    ("7:30 PM", "7:30 PM"),
    ("8:00 PM", "8:00 PM"),
    ("8:30 PM", "8:30 PM"),
    ("9:00 PM", "9:00 PM"),
    ("9:30 PM", "9:30 PM")
]

class CommentForm(forms.Form):
    author = forms.CharField(
        max_length=60,
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Your Name"}
        ),
    )
    body = forms.CharField(
        widget=forms.Textarea(
            attrs={"class": "form-control", "placeholder": "Leave a comment!"}
        )
    )


class PostModelForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "body"]
        widgets = {
            "title": forms.TextInput(attrs={'style': 'width: 225px;', 'class': 'form-control'}),

            'body': CKEditor5Widget(
                attrs={
                    'class': 'django_ckeditor_5',
                    "placeholder": "Enter your post here...",
                    'style': 'width: 600px;'
                }
            )

            # 'body': forms.Textarea(attrs={
            #     'placeholder': 'Enter your post here...',
            #     'class': 'form-control',
            #     'style': 'width: 600px;'}
            # )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)


class VisitModelForm(forms.Form):
    visit_date = forms.DateField(
        initial=timezone.localdate,
        widget=forms.DateInput(attrs={'style': 'width: 225px;', 'type': 'date', 'class': 'form-control'})
    )

class VisitDetailModelForm(forms.Form):
    visitor = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'style': 'width: 225px;', 'class': 'form-control'}),
    )

    # time_start = forms.ChoiceField(
    #     required=False,
    #     choices=VISIT_CHOICES
    # )

    # time_end = forms.ChoiceField(
    #     required=False,
    #     choices=VISIT_CHOICES
    # )