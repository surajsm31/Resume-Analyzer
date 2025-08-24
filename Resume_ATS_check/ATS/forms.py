# forms.py
from django import forms

class ResumeAnalysisForm(forms.Form):
    resume = forms.FileField()
    job_role = forms.CharField(max_length=100)
    job_description = forms.CharField(widget=forms.Textarea)
