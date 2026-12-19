from django import forms
from .models import Campaign


class CampaignForm(forms.ModelForm):
    class Meta:
        model = Campaign
        fields = ['name', 'description', 'subject', 'sender_name', 'sender_email',
                  'reply_to', 'contact_list', 'email_template', 'campaign_date',
                  'campaign_time', 'status']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
            'sender_name': forms.TextInput(attrs={'class': 'form-control'}),
            'sender_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'reply_to': forms.EmailInput(attrs={'class': 'form-control'}),
            'contact_list': forms.Select(attrs={'class': 'form-select'}),
            'email_template': forms.Select(attrs={'class': 'form-select'}),
            'campaign_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'campaign_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
    
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['contact_list'].queryset = Campaign._meta.get_field('contact_list').related_model.objects.filter(user=user)
            self.fields['email_template'].queryset = Campaign._meta.get_field('email_template').related_model.objects.filter(user=user)