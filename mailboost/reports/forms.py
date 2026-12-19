from django import forms
from .models import CampaignReport, ReportExport


class ReportExportForm(forms.ModelForm):
    class Meta:
        model = ReportExport
        fields = ['format']
        widgets = {
            'format': forms.Select(attrs={'class': 'form-select'}),
        }