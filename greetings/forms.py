from django import forms
from .models import Greeting, Memory

class GreetingForm(forms.ModelForm):
    access_password = forms.CharField(
        required=False, min_length=4, max_length=128,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
        help_text="Optional. At least 4 characters. Leave blank for a link-only greeting."
    )
    class Meta:
        model = Greeting
        fields = ["title", "recipient_name", "occasion", "intro", "message", "letter", "music"]
        widgets = {
            "message": forms.Textarea(attrs={"rows": 4}),
            "letter": forms.Textarea(attrs={"rows": 4}),
            "intro": forms.TextInput(attrs={"placeholder": "A little surprise is waiting for you…"}),
        }

    def save(self, commit=True):
        greeting = super().save(commit=False)
        password = self.cleaned_data.get("access_password", "")
        if password:
            greeting.set_access_password(password)
        if commit:
            greeting.save()
            self.save_m2m()
        return greeting

class MemoryForm(forms.ModelForm):
    class Meta:
        model = Memory
        fields = ["caption", "file"]
