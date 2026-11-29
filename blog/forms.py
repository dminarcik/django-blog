from django import forms
from .models import Post, Visit


VISIT_CHOICES = [
    ('', 'Select a time...'),
    ("8am", "8:00 AM"),
    ("83am", "8:30 AM"),
    ("9am", "9:00 AM"),
    ("93am", "9:30 AM"),
    ("10am", "10:00 AM"),
    ("103am", "10:30 AM"),
    ("11am", "11:00 AM"),
    ("113am", "11:30 AM"),
    ("12pm", "12:00 PM"),
    ("123pm", "12:30 PM"),
    ("1pm", "1:00 PM"),
    ("13pm", "1:30 PM"),
    ("2pm", "2:00 PM"),
    ("23pm", "2:30 PM"),
    ("3pm", "3:00 PM"),
    ("33pm", "3:30 PM"),
    ("4pm", "4:00 PM"),
    ("43pm", "4:30 PM"),
    ("5pm", "5:00 PM"),
    ("53pm", "5:30 PM"),
    ("6pm", "6:00 PM"),
    ("63pm", "6:30 PM"),
    ("7pm", "7:00 PM"),
    ("73pm", "7:30 PM"),
    ("8pm", "8:00 PM"),
    ("83pm", "8:30 PM"),
    ("9pm", "9:00 PM"),
    ("93pm", "9:30 PM")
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

            'body': forms.Textarea(attrs={
                'placeholder': 'Enter your post here...',
                'class': 'form-control',
                'style': 'width: 600px;'}
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)


class VisitModelForm(forms.ModelForm):
    class Meta:
        model = Visit
        fields = ["visitor", "time_start", "time_end", "visit_date"]
        widgets = {
            "visitor": forms.TextInput(attrs={'style': 'width: 225px;', 'class': 'form-control'}),

            "time_start": forms.Select(choices=VISIT_CHOICES),

            "time_end": forms.Select(choices=VISIT_CHOICES),

            'visit_date': forms.DateInput(
                attrs={'style': 'width: 225px;', 'type': 'date', 'class': 'form-control'},
                format='%Y-%m-%d'
            )
        }

