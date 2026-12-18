import requests
from django.conf import settings
from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import SMSForm
from .models import SMSLog


def send_sms_view(request):
    if request.method == 'POST':
        form = SMSForm(request.POST)
        if form.is_valid():
            recipient = form.cleaned_data['recipient']
            body = form.cleaned_data['message']

            api_key = settings.TEXTBEE_API_KEY
            device_id = settings.TEXTBEE_DEVICE_ID

            # Check for missing or placeholder credentials
            if (
                not api_key
                or not device_id
                or 'your_' in api_key
                or 'your_' in device_id
            ):
                error_text = 'SMS provider credentials are missing or not configured.'
                SMSLog.objects.create(
                    recipient=recipient,
                    message=body,
                    status='Failed',
                    error_message=error_text,
                )
                messages.error(request, f'{error_text} Check your .env file.')
                return redirect('send_sms')

            url = f'https://api.textbee.dev/api/v1/gateway/devices/{device_id}/send-sms'
            headers = {
                'x-api-key': api_key,
                'Content-Type': 'application/json',
            }
            payload = {
                'recipients': [recipient],
                'message': body,
            }

            try:
                response = requests.post(url, json=payload, headers=headers, timeout=15)

                if response.status_code in (200, 201):
                    data = response.json() if response.content else {}
                    batch_id = str(data.get('data', {}).get('smsBatchId', ''))
                    SMSLog.objects.create(
                        recipient=recipient,
                        message=body,
                        status='Submitted (queued)',
                        provider_sid=batch_id,
                    )
                    messages.success(
                        request,
                        'SMS submitted to the gateway (status: queued). '
                        'Note: submission does not yet confirm final delivery.',
                    )
                    return redirect('send_sms')

                error_text = f'Provider rejected the request (HTTP {response.status_code}).'
                SMSLog.objects.create(
                    recipient=recipient,
                    message=body,
                    status='Failed',
                    error_message=error_text,
                )
                messages.error(
                    request,
                    f'{error_text} Please verify your API key and device ID.',
                )
            except (requests.ConnectionError, requests.Timeout):
                error_text = 'Could not reach the SMS provider due to a network or connection error.'
                SMSLog.objects.create(
                    recipient=recipient,
                    message=body,
                    status='Failed',
                    error_message=error_text,
                )
                messages.error(request, error_text)
            except Exception:
                error_text = 'An unexpected error occurred while submitting the SMS.'
                SMSLog.objects.create(
                    recipient=recipient,
                    message=body,
                    status='Failed',
                    error_message=error_text,
                )
                messages.error(request, error_text)
    else:
        form = SMSForm()

    logs = SMSLog.objects.all()[:20]
    return render(request, 'sms_app/send_sms.html', {'form': form, 'logs': logs})

