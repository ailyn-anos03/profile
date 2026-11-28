from django import forms
from .models import Profile


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile

        fields = [
            'profile_picture',
            'cover_photo',
            'bio',
            'location',
            'birthday'
        ]

        widgets = {
            'profile_picture': forms.FileInput(attrs={
                'id': 'profile_picture',
                'accept': 'image/*'
            }),

            'cover_photo': forms.FileInput(attrs={
                'id': 'cover_photo',
                'accept': 'image/*'
            }),

            'bio': forms.Textarea(attrs={
                'placeholder': 'Write something about yourself...',
                'rows': 3,
                'class': 'form-control'
            }),

            'location': forms.TextInput(attrs={
                'placeholder': 'Where do you live?',
                'class': 'form-control'
            }),

            'birthday': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            })
        }
