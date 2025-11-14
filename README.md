# ProTaskHub - Enterprise Task & Project Management Platform

A professional, enterprise-grade task and project management platform built with FastAPI and React. Features advanced collaboration, real-time notifications, file management, calendar integration, and comprehensive analytics.

**Developer:** Halima Benchaa

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![React](https://img.shields.io/badge/react-19-blue.svg)

## Overview

ProTaskHub is an enterprise-grade task and project management platform that combines powerful backend APIs with a modern, responsive frontend. Designed for teams and professionals, it offers advanced collaboration tools, real-time notifications, file management, calendar integration, and comprehensive analytics.

## Key Features

### 🎯 Task Management
- **Advanced Organization** - Categories, tags, priorities, and custom statuses
- **Calendar Integration** - Due dates, recurring tasks, and deadline tracking
- **Task Dependencies** - Link related tasks and manage workflows
- **Custom Fields** - Add custom attributes to fit your workflow
- **Bulk Operations** - Update multiple tasks at once

### 👥 Team Collaboration
- **Team Workspaces** - Organize users into teams with shared access
- **Task Assignment** - Assign tasks to specific team members
- **Comments & Mentions** - Discuss tasks with @mentions
- **Role-Based Access** - Owner, editor, and viewer permissions
- **Task Sharing** - Share tasks with specific users or teams

### 📎 File Management
- **File Attachments** - Upload documents, images, and files to tasks
- **Multiple Formats** - Support for PDF, images, docs, and more
- **File Preview** - View attached files directly in the app
- **Download & Delete** - Manage attachments with ease

### 🔔 Notifications & Reminders
- **Real-time Notifications** - Get notified of important updates
- **Email Alerts** - Task assignments, mentions, and due date reminders
- **Custom Preferences** - Control which notifications you receive
- **Daily Digest** - Summary email of your tasks and activities

### 📊 Analytics & Insights
- **Dashboard Analytics** - Real-time statistics and visualizations
- **Team Performance** - Track team productivity and progress
- **Custom Reports** - Generate reports by status, priority, category
- **Activity Timeline** - Complete audit trail of all changes

### 🔒 Security & Administration
- **JWT Authentication** - Secure token-based authentication
- **Role-Based Access Control** - Admin and user roles
- **Activity Logging** - Complete audit trail
- **Data Export** - CSV and JSON export capabilities
- **Profile Customization** - User profiles with pictures

### 🌙 User Experience
- **Dark Mode** - Beautiful dark theme support
- **Advanced Search** - Powerful search and filtering
- **Responsive Design** - Works on desktop, tablet, and mobile
- **REST API** - Complete API for integrations

## Technology Stack

### Backend
- ⚡ [**FastAPI**](https://fastapi.tiangolo.com) - Modern Python web framework for building APIs
    - 🧰 [SQLModel](https://sqlmodel.tiangolo.com) - SQL database ORM with Python type hints
    - 🔍 [Pydantic](https://docs.pydantic.dev) - Data validation and settings management
    - 💾 [PostgreSQL](https://www.postgresql.org) - Powerful relational database
    - 🔐 JWT tokens for secure authentication
    - 📧 Email integration for notifications and password recovery
    - ✅ [Pytest](https://pytest.org) - Comprehensive test coverage

### Frontend
- ⚛️ [**React 19**](https://react.dev) - Latest version with modern hooks
    - 💎 [TypeScript](https://www.typescriptlang.org/) - Type-safe development
    - ⚡ [Vite](https://vitejs.dev/) - Lightning-fast build tool
    - 🎨 [Chakra UI](https://chakra-ui.com) - Beautiful, accessible component library
    - 🔄 [TanStack Query](https://tanstack.com/query) - Powerful data synchronization
    - 🧭 [TanStack Router](https://tanstack.com/router) - Type-safe routing
    - 🧪 [Playwright](https://playwright.dev) - Reliable end-to-end testing
    - 📱 Fully responsive design

### DevOps & Infrastructure
- 🐋 [Docker Compose](https://www.docker.com) - Containerized development and deployment
- 📞 [Traefik](https://traefik.io) - Modern reverse proxy with automatic HTTPS
- 🔄 GitHub Actions - Automated CI/CD pipeline
- 📊 Adminer - Database management interface

## Screenshots

### Dashboard Login
[![Login Screen](img/login.png)](img/login.png)

### Admin Dashboard
[![Admin Dashboard](img/dashboard.png)](img/dashboard.png)

### User Management
[![User Management](img/dashboard-create.png)](img/dashboard-create.png)

### Task Management
[![Task Management](img/dashboard-items.png)](img/dashboard-items.png)

### User Settings
[![User Settings](img/dashboard-user-settings.png)](img/dashboard-user-settings.png)

### Dark Mode
[![Dark Mode](img/dashboard-dark.png)](img/dashboard-dark.png)

### Interactive API Documentation
[![API Documentation](img/docs.png)](img/docs.png)

## Getting Started

### Prerequisites

Before you begin, ensure you have the following installed:
- [Docker Desktop](https://www.docker.com/products/docker-desktop) (includes Docker Compose)
- [Node.js](https://nodejs.org/) (v18 or higher)
- [Python](https://www.python.org/) 3.11+ (for local backend development)
- [Git](https://git-scm.com/)

### Quick Start with Docker

The fastest way to get ProTaskHub running:

```bash
# Clone the repository
git clone https://github.com/halimabenchaa/protaskhub.git
cd protaskhub

# Start all services
docker compose watch
```

That's it! The application will be available at:
- **Frontend Dashboard**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Database Admin**: http://localhost:8080

**Default Login Credentials:**
- Email: `admin@example.com`
- Password: `changethis`

⚠️ **Important**: Change these credentials in production!

### Local Development Setup

For frontend development with hot-reload:

```bash
# Start backend services only
docker compose up -d backend db

# Navigate to frontend directory
cd frontend

# Install dependencies with yarn
yarn install

# Start development server
yarn dev
```

Visit http://localhost:5173 to see your changes in real-time.

### Configuration

Edit the `.env` file to customize your installation:

**Security Settings (Required for Production):**
```env
SECRET_KEY=your-secret-key-here
FIRST_SUPERUSER_PASSWORD=your-admin-password
POSTGRES_PASSWORD=your-database-password
```

Generate secure keys with:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

**Email Configuration (Optional):**
```env
SMTP_HOST=smtp.gmail.com
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
EMAILS_FROM_EMAIL=noreply@taskflow.com
```

**Application Settings:**
```env
PROJECT_NAME="ProTaskHub"
STACK_NAME=protaskhub
DOMAIN=localhost
FRONTEND_HOST=http://localhost:5173
ENVIRONMENT=local
```

## Development Guide

### Backend Development

```bash
cd backend

# Install dependencies
uv sync

# Activate virtual environment
source .venv/bin/activate

# Run migrations
alembic upgrade head

# Start development server
fastapi dev app/main.py
```

Backend will be available at http://localhost:8000

### Frontend Development

```bash
cd frontend

# Install dependencies
yarn install

# Start dev server
yarn dev

# Run linter
yarn lint

# Build for production
yarn build
```

### Running Tests

**Backend Tests:**
```bash
# Inside backend directory
pytest

# With coverage
pytest --cov=app
```

**Frontend E2E Tests:**
```bash
# Inside frontend directory
npx playwright test

# Interactive mode
npx playwright test --ui
```

## Project Structure

```
protaskhub/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/     # API endpoints
│   │   │       ├── items.py           # Task/item management
│   │   │       ├── users.py           # User management
│   │   │       ├── teams.py           # Team collaboration
│   │   │       ├── files.py           # File uploads
│   │   │       ├── comments.py        # Task comments
│   │   │       ├── notifications.py   # Notifications
│   │   │       ├── analytics.py       # Analytics & stats
│   │   │       └── activity.py        # Activity logs
│   │   ├── core/           # Core configuration
│   │   ├── models.py       # Database models (15+ models)
│   │   ├── crud.py         # CRUD operations
│   │   └── main.py         # Application entry point
│   ├── tests/              # Backend tests
│   ├── alembic/            # Database migrations
│   └── uploads/            # File upload storage
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── routes/         # Application routes/pages
│   │   ├── hooks/          # Custom React hooks
│   │   ├── client/         # Generated API client
│   │   └── theme.tsx       # Chakra UI theme
│   └── tests/              # E2E tests
├── docker-compose.yml      # Docker services configuration
├── .env                    # Environment variables
├── API_DOCUMENTATION.md    # Complete API documentation
├── ARCHITECTURE.md         # System architecture
├── CONTRIBUTING.md         # Contribution guidelines
└── README.md               # This file
```

## API Endpoints

The backend provides a comprehensive REST API. Visit http://localhost:8000/docs for interactive documentation.

**Key Endpoints:**
- `POST /api/v1/login/access-token` - User authentication
- `GET /api/v1/users/me` - Get current user
- `GET /api/v1/items/` - List all items
- `POST /api/v1/items/` - Create new item
- `PUT /api/v1/items/{id}` - Update item
- `DELETE /api/v1/items/{id}` - Delete item
- `GET /api/v1/users/` - List users (admin only)
- `POST /api/v1/users/` - Create user (admin only)

## Database Schema

TaskFlow Pro uses PostgreSQL with SQLModel ORM:

**User Model:**
- Email (unique, indexed)
- Hashed password
- Full name
- Is active flag
- Is superuser flag
- Profile picture URL

**Item Model:**
- Title
- Description
- Owner (foreign key to User)
- Category
- Tags
- Created/Updated timestamps

## Deployment

### Docker Deployment

```bash
# Build images
docker compose build

# Start in production mode
docker compose -f docker-compose.yml up -d

# View logs
docker compose logs -f
```

### Environment Variables for Production

```env
DOMAIN=your-domain.com
ENVIRONMENT=production
SECRET_KEY=<generated-secret>
FIRST_SUPERUSER_PASSWORD=<secure-password>
POSTGRES_PASSWORD=<secure-password>
```

For detailed deployment instructions, see [deployment.md](./deployment.md).

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Security

- All passwords are hashed using bcrypt
- JWT tokens for authentication
- CORS properly configured
- SQL injection protection via SQLModel
- Environment variables for sensitive data

## Troubleshooting

**Database connection issues:**
```bash
# Reset database
docker compose down -v
docker compose up -d
```

**Frontend not loading:**
```bash
# Clear node modules and reinstall
cd frontend
rm -rf node_modules package-lock.json
yarn install
```

**Backend errors:**
```bash
# Check logs
docker compose logs backend

# Restart backend
docker compose restart backend
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Halima Benchaa**

Full Stack Developer specializing in Python, FastAPI, React, and modern web technologies.

## Acknowledgments

Built with modern technologies and best practices:
- FastAPI for the elegant Python backend
- React for the dynamic frontend
- Docker for containerization
- PostgreSQL for reliable data storage

---

⭐ If you find this project useful, please consider giving it a star on GitHub!
