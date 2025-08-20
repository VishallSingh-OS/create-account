from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter your password'}),
        required=True
    )
    confirm_password = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter your password again'}),
        required=True
    )

    class Meta:
        model = Profile
        exclude = ('password',)

        labels = {
            'hobbies_music': 'Music',
            'hobbies_sports': 'Sports',
            'hobbies_travel': 'Travel',
            'hobbies_movies': 'Movies',
        }

        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your first name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your last name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter your email'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'gender': forms.RadioSelect(), 


            'source_of_income': forms.Select(attrs={'class': 'form-select'}),
            'income': forms.NumberInput(attrs={'type': 'range', 'class': 'form-range', 'min': '0', 'max': '1000000', 'step': '1000',}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'profile_picture': forms.FileInput(attrs={'class': 'form-control'}),
            


            'music': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'sports': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'travel': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'movies': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean(self):

        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            
            raise forms.ValidationError("Passwords do not match.")

        return cleaned_data
