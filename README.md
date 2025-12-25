# MakDot Systems Website

A professional, modern, and responsive website for MakDot Systems - an IT and digital solutions service provider specializing in mobile apps, web applications, frontend & backend development, UI/UX design, cloud integration, and enterprise solutions.

## Features

- **Hero Section** with compelling headline and call-to-action buttons
- **Services Section** showcasing all key offerings:
  - FinTech Solutions
  - Healthcare Applications
  - E-Commerce & POS Systems
  - IoT & BLE Device Applications
  - Real-Time Sync & Cloud Integration
  - Frontend & Backend Development
  - UI/UX Design Excellence
  - App Store & Web Deployment
  - Maintenance & Support
- **About/Why Choose Us** section with process overview
- **Portfolio** section showcasing projects
- **FAQs** section
- **Contact** form with validation
- **Responsive Design** for all devices
- **Modern UI/UX** with smooth animations

## Technology Stack

- **Backend**: Django 6.0
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with modern design patterns

## Setup Instructions

1. **Clone the repository** (if not already done):
   ```bash
   git clone https://github.com/Zarkkhan16/makdot_web.git
   cd makdot_web
   ```

2. **Create and activate virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations** (if needed):
   ```bash
   python manage.py migrate
   ```

5. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

6. **Access the website**:
   Open your browser and navigate to `http://127.0.0.1:8000/`

## Project Structure

```
makdot_web/
├── makdot_web/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── website/             # Main website app
│   ├── templates/
│   │   └── website/
│   │       └── index.html
│   ├── views.py
│   └── urls.py
├── static/              # Static files (CSS, JS, images)
│   └── css/
│       └── style.css
├── requirements.txt
└── manage.py
```

## Color Scheme

Based on MakDot Systems branding:
- **Primary Blue**: #1a3a5f
- **Secondary Teal**: #2dd4bf
- **Light Grey**: #f5f5f5

## Development

To make changes:
1. Edit HTML templates in `website/templates/website/`
2. Edit CSS in `static/css/style.css`
3. Edit views in `website/views.py`
4. Restart the development server to see changes

## Deployment

For production deployment:
1. Set `DEBUG = False` in `settings.py`
2. Update `ALLOWED_HOSTS` with your domain
3. Run `python manage.py collectstatic` to collect static files
4. Configure your web server (nginx, Apache, etc.)
5. Use a production WSGI server (gunicorn, uWSGI)

## License

Copyright © 2025 MakDot Systems. All rights reserved.

