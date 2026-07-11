# Career Hub - Job Portal

A modern, full-featured job portal application built with Django. Connecting job seekers with employers in a seamless, user-friendly platform.

![Django](https://img.shields.io/badge/Django-5.2.1-green)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Status-Active-success)

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Features

### For Job Seekers (Candidates)
- 🔍 **Advanced Job Search** - Filter jobs by category, location, salary, experience, and skills
- 📋 **Job Applications** - Apply to jobs with one click
- ⭐ **Save Jobs** - Bookmark favorite job postings for later
- 👤 **Profile Management** - Create and manage your professional profile
- 📄 **Resume Upload** - Upload and manage your resume
- 📊 **Application Tracking** - Track all your job applications and their status
- 🔔 **Notifications** - Get notified about new jobs and application updates
- 💼 **Skills Management** - Showcase your skills and experience

### For Recruiters
- 📝 **Post Jobs** - Create and manage job postings
- 👥 **Candidate Management** - View and manage applications
- 📧 **Communication** - Review candidate profiles and send messages
- 📊 **Analytics** - Track job posting performance and applicant statistics
- 🏢 **Company Profile** - Manage your company information
- 🎯 **Targeted Hiring** - Post to specific job categories

### General Features
- 🔐 **Secure Authentication** - User registration and login with role-based access
- 📱 **Responsive Design** - Works seamlessly on desktop, tablet, and mobile
- 🎨 **Modern UI/UX** - Beautiful, intuitive interface with smooth animations
- ⚡ **Fast Performance** - Optimized database queries and caching
- 🔍 **SEO Friendly** - Optimized for search engines
- 🌙 **Professional Theme** - Gradient design with consistent color scheme

## 🛠 Tech Stack

### Backend
- **Django 5.2.1** - Web framework
- **Python 3.8+** - Programming language
- **SQLite/PostgreSQL** - Database
- **Pillow** - Image processing

### Frontend
- **Bootstrap 5** - CSS framework
- **HTMX** - Dynamic interactions
- **Font Awesome** - Icons
- **Chart.js** - Data visualization

### Deployment
- **Gunicorn** - WSGI server
- **WhiteNoise** - Static files serving
- **Docker** - Containerization (optional)

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Setup Steps

1. **Clone the Repository**
```bash
git clone https://github.com/yourusername/jobportal.git
cd jobportal
```

2. **Create Virtual Environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Environment Configuration**
```bash
# Copy the example env file
cp .env.example .env

# Edit .env with your configuration
# Set DEBUG=True for development
# Keep SECRET_KEY secure in production
```

5. **Database Setup**
```bash
# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load initial data (optional)
python manage.py loaddata initial_data
```

6. **Create Logs Directory**
```bash
mkdir logs
```

7. **Run Development Server**
```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root with the following variables:

```env
# Django
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DATABASE_URL=sqlite:///db.sqlite3

# Email
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# Security (for production)
SECURE_SSL_REDIRECT=False
SESSION_COOKIE_SECURE=False
CSRF_COOKIE_SECURE=False
SECURE_HSTS_SECONDS=0
```

### Database Configuration

**Development (SQLite - Default)**
```python
# .env
DATABASE_URL=sqlite:///db.sqlite3
```

**Production (PostgreSQL)**
```python
# .env
DATABASE_URL=postgresql://user:password@localhost:5432/jobportal
```

## 🚀 Usage

### Creating Test Data

```bash
# Create sample data
python manage.py shell
```

### Django Admin

Access the admin panel at `http://localhost:8000/admin` with your superuser credentials.

### User Roles

- **Candidate**: Job seeker can browse and apply for jobs
- **Recruiter**: Employer can post jobs and manage applications

## 📁 Project Structure

```
jobportal/
├── config/                 # Project configuration
│   ├── settings.py        # Django settings
│   ├── urls.py            # URL routing
│   ├── wsgi.py            # WSGI configuration
│   └── asgi.py            # ASGI configuration
│
├── accounts/              # User authentication & profiles
│   ├── models.py          # User models
│   ├── views.py           # Authentication views
│   ├── forms.py           # User forms
│   └── urls.py            # Account URLs
│
├── jobs/                  # Job listings
│   ├── models.py          # Job models
│   ├── views.py           # Job views
│   └── urls.py            # Job URLs
│
├── companies/             # Company profiles
│   ├── models.py          # Company models
│   ├── views.py           # Company views
│   └── urls.py            # Company URLs
│
├── applications/          # Job applications
│   ├── models.py          # Application models
│   ├── views.py           # Application views
│   └── urls.py            # Application URLs
│
├── core/                  # Core functionality
│   ├── views.py           # Core views (home, etc)
│   └── urls.py            # Core URLs
│
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── accounts/          # Account templates
│   ├── jobs/              # Job templates
│   ├── companies/         # Company templates
│   └── applications/      # Application templates
│
├── static/                # Static files
│   ├── css/               # Stylesheets
│   ├── js/                # JavaScript files
│   └── images/            # Images
│
├── media/                 # User uploaded files
│   ├── resumes/           # Uploaded resumes
│   └── profile_pictures/  # Profile images
│
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables example
├── README.md             # This file
└── db.sqlite3            # SQLite database (dev only)
```

## 🔌 API Endpoints

### Authentication
- `POST /accounts/login/` - User login
- `POST /accounts/register/` - User registration
- `GET /accounts/logout/` - User logout
- `GET /accounts/profile/` - View user profile

### Jobs
- `GET /jobs/` - List all jobs
- `GET /jobs/<slug>/` - Job details
- `POST /jobs/` - Create job (recruiter only)
- `PUT /jobs/<slug>/` - Update job (recruiter only)
- `DELETE /jobs/<slug>/` - Delete job (recruiter only)

### Applications
- `POST /jobs/<slug>/apply/` - Apply for job
- `GET /applications/` - View applications
- `GET /applications/<id>/` - Application details
- `PUT /applications/<id>/` - Update application status

### Companies
- `GET /companies/` - List companies
- `GET /companies/<slug>/` - Company details
- `POST /companies/` - Create company (recruiter only)

## 🌐 Deployment

### Using Gunicorn

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Using Docker

```bash
# Build image
docker build -t jobportal .

# Run container
docker run -p 8000:8000 jobportal
```

### Production Checklist

- [ ] Set `DEBUG=False` in `.env`
- [ ] Generate a strong `SECRET_KEY`
- [ ] Set `ALLOWED_HOSTS` to your domain
- [ ] Configure database to PostgreSQL or MySQL
- [ ] Set up proper email configuration
- [ ] Enable HTTPS/SSL
- [ ] Configure security settings (HTTPS redirect, cookies, etc.)
- [ ] Use environment variables for sensitive data
- [ ] Set up logging and monitoring
- [ ] Collect static files: `python manage.py collectstatic`
- [ ] Set up database backups
- [ ] Configure media file storage (S3, etc.)

### Deploying on Heroku

```bash
# Create Procfile
echo "web: gunicorn config.wsgi" > Procfile

# Create runtime.txt
echo "python-3.11.0" > runtime.txt

# Deploy
git push heroku main
```

### Deploying on PythonAnywhere

1. Clone repository
2. Create virtual environment
3. Install dependencies
4. Configure web app in PythonAnywhere
5. Set environment variables
6. Run `collectstatic`

### Deploying on AWS/DigitalOcean

1. Set up Ubuntu server
2. Install Python, PostgreSQL
3. Clone repository
4. Create virtual environment
5. Install dependencies
6. Configure Gunicorn and Nginx
7. Set up SSL with Let's Encrypt
8. Configure firewall

## 🧪 Testing

```bash
# Run tests
python manage.py test

# Run tests with coverage
pip install coverage
coverage run --source='.' manage.py test
coverage report
```

## 🐛 Troubleshooting

### Static Files Not Loading
```bash
# Collect static files
python manage.py collectstatic --noinput
```

### Migration Issues
```bash
# Reset migrations
python manage.py migrate --fake-initial
```

### Database Errors
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

## 📝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Support

For support, email support@careerhub.com or open an issue on GitHub.

## 🙏 Acknowledgments

- Django community
- Bootstrap team
- HTMX developers
- All contributors

---

**Made with ❤️ by Career Hub Team**

Last Updated: 2024
