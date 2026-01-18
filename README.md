# ResumeCraft - Professional Resume Builder & Portfolio Generator

A production-grade Django full-stack web application that looks and feels like a modern SaaS product. Accessible online with no billing, subscriptions, or cloud lock-in.

## Features

- ✅ **ATS-Friendly Resume Builder** - Create professional resumes optimized for Applicant Tracking Systems
- ✅ **Portfolio Generator** - Automatically generate portfolio websites from resume data
- ✅ **Multiple Templates** - Professionally designed templates for different industries
- ✅ **PDF Export** - Export clean, professional PDFs (currently HTML export due to Windows compatibility)
- ✅ **Online Access** - Access from anywhere with internet connection
- ✅ **Privacy Focused** - Your data stays on your machine, no tracking or data collection
- ✅ **Free Forever** - No subscriptions, no hidden fees, completely free to use

## Tech Stack

- **Python 3.11**
- **Django 5.x**
- **Django REST Framework**
- **Tailwind CSS** (via CDN)
- **SQLite** (local database)
- **WeasyPrint** (for PDF generation - disabled on Windows)

## Quick Start

### 1. Clone and Setup

```bash
# Navigate to your project directory
cd Resumecradft

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\Activate.ps1
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install django==5.0 djangorestframework pillow weasyprint python-decouple
```

### 2. Database Setup

```bash
# Create database migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser
```

### 3. Run the Application

```bash
# Start development server
python manage.py runserver

# Visit http://127.0.0.1:8000/
```

## Project Structure

```
Resumecradft/
├── resumecraft/           # Main project settings
├── core/                  # Core application (auth, dashboard)
├── resumes/               # Resume builder functionality
├── portfolio/             # Portfolio generator
├── templates/             # HTML templates
├── static/                # Static files
├── media/                 # Uploaded media files
└── manage.py              # Django management script
```

## Key Components

### Authentication System
- User registration and login
- Session-based authentication
- Password reset functionality
- Protected routes for authenticated users

### Resume Builder
- Create, edit, and manage multiple resumes
- Sections include:
  - Profile information
  - Professional summary
  - Skills (organized by categories)
  - Work experience
  - Education
  - Projects
  - Certifications
- Drag-and-drop reordering of sections
- Multiple resume templates

### Portfolio Generator
- Auto-generated portfolio websites
- Customizable portfolio settings
- Public/private portfolio toggle
- View counter analytics
- SEO-friendly URLs

### Dashboard
- Resume overview cards
- Portfolio status monitoring
- Quick action buttons
- Empty state designs
- Recent activity tracking

## Development Notes

### PDF Export
Currently exports as HTML due to WeasyPrint compatibility issues on Windows. To enable PDF export:

1. Install GTK3 runtime for Windows
2. Uncomment WeasyPrint imports in `resumes/views.py`
3. Change export format back to PDF

### Customization
- Templates are located in `/templates/`
- Static assets in `/static/`
- Settings can be configured in `resumecraft/settings.py`
- Environment variables can be managed with python-decouple

## Deployment

This application is designed to run locally, but can be deployed to any hosting provider that supports Django:

1. Set `DEBUG = False` in settings
2. Configure proper secret key
3. Set up production database
4. Configure static file serving
5. Set up SSL certificate

## Contributing

Since this is a local application, contributions focus on:
- Bug fixes
- Feature enhancements
- Template improvements
- Performance optimizations

## License

This project is open source and available under the MIT License.

## Support

For support, please check:
- Documentation (coming soon)
- GitHub issues
- Community forums

---

**Note**: This is an online web application. All data is securely stored and accessible from any device with internet access.