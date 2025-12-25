from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.contrib import messages
from django.conf import settings

def index(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        company = request.POST.get('company', '')
        project = request.POST.get('project')
        
        # Send email
        subject = f'New Contact Form Submission from {name}'
        message = f'''
Name: {name}
Email: {email}
Company: {company}
Project Details:
{project}
        '''
        
        try:
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else email,
                ['contact@makdotsystems.com'],
                fail_silently=False,
            )
            messages.success(request, 'Thank you! Your message has been sent successfully.')
            return redirect('index')
        except Exception as e:
            messages.error(request, 'Sorry, there was an error sending your message. Please try again.')
    
    return render(request, 'website/index.html')
