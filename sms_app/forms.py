import re
from django import forms


class SMSForm(forms.Form):
    recipient = forms.CharField(
        max_length=20,
        required=True,
        label='Recipient Phone Number',
        widget=forms.TextInput(attrs={
            'placeholder': '+639171234567',
            'class': 'form-input',
            'id': 'id_recipient',
        }),
        error_messages={'required': 'Please enter a recipient phone number.'},
    )
    message = forms.CharField(
        required=True,
        max_length=1600,
        label='Message',
        widget=forms.Textarea(attrs={
            'rows': 4,
            'placeholder': 'Type your SMS message here...',
            'class': 'form-input',
            'id': 'id_message',
        }),
        error_messages={'required': 'Please enter a message before sending.'},
    )

    def clean_recipient(self):
        number = self.cleaned_data.get('recipient', '').strip()
        if not re.fullmatch(r'\+[1-9]\d{7,14}', number):
            raise forms.ValidationError(
                'Enter a valid phone number in international (E.164) format, e.g., +639171234567.'
            )
        return number

    def clean_message(self):
        msg = self.cleaned_data.get('message', '').strip()
        if not msg:
            raise forms.ValidationError('Message cannot be empty or spaces only.')
        return msg
