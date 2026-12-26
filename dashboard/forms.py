
from django import forms
from django.core.validators import RegexValidator
from .models import Monitor


class MonitorForm(forms.ModelForm):

    name = forms.CharField(
        max_length=100,
        validators=[
            RegexValidator(
                regex=r'^[a-zA-Z0-9 _-]+$',
                message="Only letters, numbers, spaces, hyphens and underscores are allowed."
            )
        ]
    )

    check_interval = forms.IntegerField(
        min_value=30,
        max_value=3600,
        error_messages={
            'min_value': 'Minimum check interval is 30 seconds.',
            'max_value': 'Maximum check interval is 3600 seconds.',
        }
    )

    class Meta:
        model = Monitor
        fields = [
            'name',
            'url',
            'monitor_type',
            'check_interval',
        ]

    def clean_url(self):
        url = self.cleaned_data['url']

        if not url.startswith(('http://', 'https://')):
            raise forms.ValidationError(
                'Only HTTP and HTTPS URLs are allowed.'
            )

        return url

    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if len(name) < 3:
            raise forms.ValidationError(
                'Monitor name must contain at least 3 characters.'
            )

        return name

    def clean(self):
        cleaned_data = super().clean()
        name = cleaned_data.get('name')
        url = cleaned_data.get('url')

        if name and url:
            duplicate = Monitor.objects.filter(
                name__iexact=name,
                url__iexact=url
            )

        # Exclude the current monitor while editing
        if self.instance.pk:
            duplicate = duplicate.exclude(pk=self.instance.pk)

        if duplicate.exists():
            raise forms.ValidationError(
                'A monitor with this name and URL already exists.'
            )
        return cleaned_data
