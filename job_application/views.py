import logging

from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render

from .forms import ApplicationForm

logger = logging.getLogger(__name__)


def index(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save()

            body = (
                f"Hi {application.first_name},\n\n"
                "Thank you for applying. We received your application and will be in touch."
            )
            try:
                EmailMessage("Application received", body, to=[application.email]).send()
            except Exception:  # the application is saved even if email delivery fails
                logger.exception("Could not send confirmation email to %s", application.email)

            messages.success(request, f"Thanks {application.first_name}, your application was submitted successfully!")
            return redirect("index")  # Post/Redirect/Get prevents duplicate submissions on refresh
    else:
        form = ApplicationForm()

    return render(request, "index.html", {"form": form})
