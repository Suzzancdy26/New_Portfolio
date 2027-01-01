# Sujan Chaudhary — Personal Developer Portfolio (Django)

A modern, responsive, Sage & Pear developer portfolio built with **Python**, **Django 6**, **HTML5**, **CSS3**, and **Vanilla JavaScript**.

## Features Implemented

- **Sticky Responsive Navbar** with `SC` monogram mark, smooth scrolling, active section highlighting (Intersection Observer), transparent-to-blur scroll transition, and mobile drawer menu that closes automatically on link click or `Escape`.
- **Hero Section** with two-column editorial layout, availability indicator, rotating role typewriter (`Aspiring Software Developer`, `UI/UX Enthusiast`, `Python Developer`, `Web Development Enthusiast`, `Technology Explorer`), bespoke CSS/SVG developer visual card with floating tech badges, and editable social icon placeholders.
- **About Me & Milestone Timeline** featuring bio, core interests, developer profile card, and animated timeline highlighting Rehdon College (+2), ASMT (BSc CSIT), Hackathon 2025 (Best UI/UX Design), and Tokha Municipality (Basic AI Training).
- **Technical Skills** organized into 5 categories with honest, editable student-level familiarity progress bars animated when scrolled into view.
- **Projects Showcase** (`CSIT Planner Hub`, `Bank Management System`, `Python Calculator`, `AI Search Algorithms`) with category filter tabs (`All`, `Web`, `Python`, `AI`), bespoke CSS/SVG card previews, and an accessible interactive detail modal.
- **Achievements & Education** prominently spotlighting the **Best UI/UX Design — Hackathon 2025** award alongside a factual snapshot strip (no invented stats) and dedicated education timeline.
- **Django-Backed Contact Form** with server-side and client-side validation, CSRF protection, honeypot spam guard, SQLite database persistence (`ContactMessage`), Django Admin inbox, progressive AJAX submission with non-JS POST fallback, and optional SMTP email forwarding via environment variables.
- **Accessibility & SEO** including semantic HTML5 landmarks, Open Graph/Twitter cards, custom SVG favicon, `robots.txt`, keyboard focus outlines, skip link, and `prefers-reduced-motion` support.
- **Dynamic Footer & Scroll Progress** with server-rendered copyright year (plus JS fallback) and circular back-to-top button.

## Project Structure

```text
web/
├── manage.py
├── requirements.txt
├── .env.example
├── README.md
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── portfolio/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── data.py                  # Single source of truth for editable content
    ├── forms.py                 # ContactForm with validation & honeypot
    ├── models.py                # ContactMessage database model
    ├── tests.py                 # Automated test suite
    ├── urls.py
    ├── views.py
    ├── migrations/
    ├── templates/
    │   └── portfolio/
    │       ├── base.html
    │       ├── index.html
    │       └── partials/
    │           ├── _navbar.html
    │           ├── _hero.html
    │           ├── _about.html
    │           ├── _skills.html
    │           ├── _projects.html
    │           ├── _achievements.html
    │           ├── _education.html
    │           ├── _contact.html
    │           └── _footer.html
    └── static/
        └── portfolio/
            ├── css/style.css
            ├── js/script.js
            └── images/
                ├── favicon.svg
                └── og-preview.svg
```

## Installation & Running Locally

```bash
# 1. Create and activate a virtual environment (optional if Django is already installed)
python3 -m venv .venv
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply database migrations
python3 manage.py makemigrations
python3 manage.py migrate

# 4. Run Django system checks & tests
python3 manage.py check
python3 manage.py test

# 5. (Optional) Create an admin account to view contact messages
python3 manage.py createsuperuser

# 6. Start the development server
python3 manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser. View received contact messages at `http://127.0.0.1:8000/admin/`.

## Editing Personal Information

All personal content lives in one file: **`portfolio/data.py`**.

- Update `PROFILE` for your name, title, bio, roles, location, and SEO tags.
- Add a personal photograph inside `portfolio/static/portfolio/images/` (e.g., `sujan.jpg`) and set `'portrait_static_path': 'portfolio/images/sujan.jpg'` inside `PROFILE` to replace the architectural `SC` monogram in the hero card.
- Edit `ABOUT`, `SKILL_CATEGORIES`, `PROJECTS`, `ACHIEVEMENTS`, `FACTUAL_SNAPSHOT`, and `EDUCATION` directly in `portfolio/data.py`.

## Connecting GitHub, LinkedIn & Project Links

In `portfolio/data.py`:

```python
PROFILE = {
    ...
    'email': 'you@example.com',
    'github_url': 'https://github.com/your-username',
    'linkedin_url': 'https://www.linkedin.com/in/your-username',
}
```

And inside each item of `PROJECTS`:

```python
'live_url': 'https://your-demo-link.com',
'github_url': 'https://github.com/your-username/repo-name',
```

While any link is `None`, the UI cleanly renders an honest placeholder note instead of a broken link.

## Configuring the Contact Form (Optional Email Forwarding)

By default, every valid contact submission is **saved securely to SQLite** and immediately viewable in **Django Admin** (`/admin/`), without exposing any credentials.

To also forward notifications via SMTP (Django 6.1 `MAILERS` configuration), set these environment variables (see `.env.example`):

```bash
export CONTACT_EMAIL_ENABLED=True
export CONTACT_RECIPIENT_EMAIL=your-inbox@example.com
export DEFAULT_FROM_EMAIL=portfolio@yourdomain.com
export SMTP_HOST=smtp.yourprovider.com
export SMTP_PORT=587
export SMTP_USER=your-smtp-user
export SMTP_PASSWORD=your-smtp-app-password
export SMTP_USE_TLS=True
```
# New_Portfolio
