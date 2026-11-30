from django import forms
from .models import Inquiry

class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ["name", "email", "destination", "message"]
    def clean_message(self):
        m = self.cleaned_data["message"].strip()
        if len(m) < 10:
            raise forms.ValidationError("Please write at least 10 characters.")
        return m
