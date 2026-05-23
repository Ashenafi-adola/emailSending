from django.shortcuts import render
from django.core.mail import send_mail
from django.contrib import messages

def index(request):
    if request.method == "POST":
        subject = request.POST.get("subject")
        message = request.POST.get("message")
        send_mail(
                subject,
                message,
                "ashenafiadola05@gmail.com",
                ["ashenafiadola93@gmail.com"],
                fail_silently=False,
            )

    return render(request, 'main/index.html', {})