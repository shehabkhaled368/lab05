from django import forms
from .models import Contact

class ContactForm(forms.Form):
    name = forms.CharField(label="Full Name", max_length=100, required=True)
    email = forms.EmailField(required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=True)
    message = forms.CharField(widget=forms.Textarea, required=False)

class ContactModelForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["name", "email", "message"]
        widgets = {
            "email": forms.EmailInput(attrs={"placeholder": "Enter your email"}),
        }
