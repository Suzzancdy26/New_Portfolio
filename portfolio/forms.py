"""Forms and validation for the portfolio contact workflow."""

from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    """Validated contact form with honeypot spam protection."""

    # Hidden honeypot field — legitimate users leave this blank.
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                'tabindex': '-1',
                'autocomplete': 'off',
                'aria-hidden': 'true',
                'class': 'hp-field',
            }
        ),
    )

    class Meta:
        model = ContactMessage
        fields = ['full_name', 'email', 'subject', 'message']
        labels = {
            'full_name': 'Full Name',
            'email': 'Email Address',
            'subject': 'Subject',
            'message': 'Message',
        }
        widgets = {
            'full_name': forms.TextInput(
                attrs={
                    'placeholder': 'Your full name',
                    'autocomplete': 'name',
                    'minlength': 2,
                    'maxlength': 120,
                    'required': True,
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'placeholder': 'you@example.com',
                    'autocomplete': 'email',
                    'maxlength': 254,
                    'required': True,
                }
            ),
            'subject': forms.TextInput(
                attrs={
                    'placeholder': 'Internship, collaboration, or project idea',
                    'minlength': 3,
                    'maxlength': 180,
                    'required': True,
                }
            ),
            'message': forms.Textarea(
                attrs={
                    'placeholder': 'Tell me a bit about your project, role, or idea...',
                    'rows': 5,
                    'minlength': 10,
                    'maxlength': 3000,
                    'required': True,
                }
            ),
        }
        error_messages = {
            'full_name': {
                'required': 'Please enter your full name.',
                'max_length': 'Please keep your name under 120 characters.',
            },
            'email': {
                'required': 'Please enter your email address.',
                'invalid': 'Please enter a valid email address.',
            },
            'subject': {
                'required': 'Please add a subject for your message.',
                'max_length': 'Please keep the subject under 180 characters.',
            },
            'message': {
                'required': 'Please write a short message before sending.',
                'max_length': 'Please keep your message under 3,000 characters.',
            },
        }

    def clean_full_name(self) -> str:
        value = self.cleaned_data['full_name'].strip()
        if len(value) < 2:
            raise forms.ValidationError('Please enter at least 2 characters for your name.')
        return value

    def clean_email(self) -> str:
        return self.cleaned_data['email'].strip().lower()

    def clean_subject(self) -> str:
        value = self.cleaned_data['subject'].strip()
        if len(value) < 3:
            raise forms.ValidationError('Please enter a subject of at least 3 characters.')
        return value

    def clean_message(self) -> str:
        value = self.cleaned_data['message'].strip()
        if len(value) < 10:
            raise forms.ValidationError('Please share at least 10 characters in your message.')
        return value

    def clean_website(self) -> str:
        value = self.cleaned_data.get('website', '').strip()
        if value:
            raise forms.ValidationError('Spam protection triggered.')
        return value
