"""Views for Sujan Chaudhary's developer portfolio."""

from __future__ import annotations

import logging
from datetime import datetime

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_GET, require_POST

from . import data
from .forms import ContactForm

logger = logging.getLogger(__name__)


def _build_context(form: ContactForm | None = None) -> dict:
    """Assemble all template context data from the central data module."""
    return {
        'profile': data.PROFILE,
        'about': data.ABOUT,
        'skill_categories': data.SKILL_CATEGORIES,
        'projects': data.PROJECTS,
        'achievements': data.ACHIEVEMENTS,
        'factual_snapshot': data.FACTUAL_SNAPSHOT,
        'education_list': data.EDUCATION,
        'current_year': datetime.now().year,
        'contact_form': form if form is not None else ContactForm(),
        'email_notifications_active': bool(
            settings.CONTACT_EMAIL_ENABLED and settings.CONTACT_RECIPIENT_EMAIL
        ),
    }


def _try_send_notification_email(contact_msg) -> bool:
    """
    Send an email notification only when SMTP delivery is explicitly enabled
    via environment variables. Returns True only if mail dispatch succeeded.
    """
    if not (settings.CONTACT_EMAIL_ENABLED and settings.CONTACT_RECIPIENT_EMAIL):
        return False

    try:
        email = EmailMessage(
            subject=f'[Portfolio Inquiry] {contact_msg.subject}',
            body=(
                f'New contact message received via your portfolio.\n\n'
                f'Name: {contact_msg.full_name}\n'
                f'Email: {contact_msg.email}\n'
                f'Subject: {contact_msg.subject}\n\n'
                f'Message:\n{contact_msg.message}\n'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[settings.CONTACT_RECIPIENT_EMAIL],
            reply_to=[contact_msg.email],
        )
        sent_count = email.send(fail_silently=False)
        return sent_count > 0
    except Exception:
        logger.exception('Failed to dispatch portfolio contact email notification.')
        return False


def home(request: HttpRequest) -> HttpResponse:
    """Render the main portfolio page and handle classic non-JS POST fallback."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_msg = form.save()
            emailed = _try_send_notification_email(contact_msg)
            if emailed:
                messages.success(
                    request,
                    'Thank you! Your message has been received and forwarded to Sujan.',
                )
            else:
                messages.success(
                    request,
                    'Thank you! Your message has been saved securely in the portfolio inbox.',
                )
            return redirect(f"{reverse('portfolio:home')}#contact")
        messages.error(
            request,
            'Please review the highlighted fields and try submitting again.',
        )
        return render(request, 'portfolio/index.html', _build_context(form), status=400)

    return render(request, 'portfolio/index.html', _build_context())


@require_POST
def contact_submit(request: HttpRequest) -> JsonResponse:
    """Handle progressive-enhancement AJAX contact submissions with CSRF protection."""
    form = ContactForm(request.POST)
    if not form.is_valid():
        return JsonResponse(
            {
                'ok': False,
                'message': 'Please check the highlighted fields and try again.',
                'errors': {
                    field: [str(err) for err in errs]
                    for field, errs in form.errors.items()
                },
            },
            status=400,
        )

    contact_msg = form.save()
    emailed = _try_send_notification_email(contact_msg)

    if emailed:
        feedback = 'Thank you! Your message has been received and forwarded successfully.'
    else:
        feedback = (
            'Thank you! Your message has been saved securely in the portfolio inbox.'
        )

    return JsonResponse(
        {
            'ok': True,
            'message': feedback,
            'saved_id': contact_msg.pk,
            'email_forwarded': emailed,
        },
        status=201,
    )


@require_GET
def robots_txt(request: HttpRequest) -> HttpResponse:
    """Serve a simple, valid robots.txt for search engine indexing."""
    content = 'User-agent: *\nAllow: /\nDisallow: /admin/\n'
    return HttpResponse(content, content_type='text/plain; charset=utf-8')
