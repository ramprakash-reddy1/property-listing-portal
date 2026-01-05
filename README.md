# Property Listing Portal

A complete, production-ready web application for managing property listings, customer inquiries, and construction portfolio.

## 🏗️ Architecture

- **Backend**: FastAPI (Python) with PostgreSQL
- **Frontend**: Next.js 14 (React + TypeScript)
- **Authentication**: JWT-based with role-based access control
- **File Storage**: S3-compatible cloud storage
- **Deployment**: Docker + Docker Compose

## 📋 Features

### Property Management
- List, create, update, and delete properties
- Multiple property types (House, Flat, Plot, Commercial)
- Property status tracking (Available, Sold, Rented)
- Image upload and management
- Advanced filtering and search

### Customer Inquiries
- Public inquiry submission
- Inquiry status management (New, Contacted, Closed)
- Internal notes and assignment
- Email notifications (optional)

### Portfolio Management
- Showcase completed construction projects
- Project categorization (Interior, Exterior, Commercial)
- Image galleries
- Public portfolio display

### Access Control
- **Admin**: Full system access
- **Staff**: Manage properties, inquiries, and portfolio
- **Public**: Browse properties and submit inquiries

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for local development)
- Python 3.11+ (for local development)

### Using Docker (Recommended)

1. **Clone the repository**
   ```bash
   cd "Property Listing Portal"
   ```

2. **Set up environment variables**
   ```bash
   # Backend
   cp backend/.env.example backend/.env
   
   # Frontend
   cp frontend/.env.local.example frontend/.env.local
   ```

3. **Start all services**
   ```bash
   docker-compose up
   ```

4. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Local Development

#### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration

# Run the server
uvicorn app.main:app --reload
```

#### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Set up environment variables
cp .env.local.example .env.local
# Edit .env.local with your configuration

# Run the development server
npm run dev
```

## 📁 Project Structure

```
Property Listing Portal/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── core/           # Security, permissions, storage
│   │   ├── models/         # Database models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── config.py       # Configuration
│   │   ├── database.py     # Database setup
│   │   └── main.py         # FastAPI app
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/               # Next.js frontend
│   ├── src/
│   │   ├── app/           # Next.js app router
│   │   ├── components/    # React components
│   │   ├── contexts/      # React contexts
│   │   ├── lib/           # API client and utilities
│   │   └── styles/        # Global styles
│   ├── package.json
│   └── Dockerfile
│
└── docker-compose.yml     # Docker orchestration
```

## 🔐 Authentication

### Creating an Admin User

After starting the backend, create an admin user:

```bash
# Using the API
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "admin123",
    "full_name": "Admin User",
    "role": "admin"
  }'
```

### Login

Navigate to http://localhost:3000/auth/login and use your credentials.

## 📚 API Documentation

Interactive API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🗄️ Database

The application uses PostgreSQL. Database tables are created automatically on first run.

### Manual Migration (if needed)

```bash
cd backend
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

## 🌐 Deployment

### Environment Variables

**Backend (.env)**:
- `DATABASE_URL`: PostgreSQL connection string
- `JWT_SECRET`: Secret key for JWT tokens (use `openssl rand -hex 32`)
- `S3_BUCKET`, `S3_ACCESS_KEY`, `S3_SECRET_KEY`: S3 storage credentials
- `CORS_ORIGINS`: Allowed frontend origins

**Frontend (.env.local)**:
- `NEXT_PUBLIC_API_URL`: Backend API URL
- `NEXT_PUBLIC_SITE_URL`: Frontend site URL

### Production Deployment

1. **Update environment variables** for production
2. **Build Docker images**:
   ```bash
   docker-compose -f docker-compose.prod.yml build
   ```
3. **Deploy to cloud** (AWS, DigitalOcean, etc.)

See `system_design.md` for detailed deployment architecture.

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 📖 Documentation

- [System Design](../brain/system_design.md) - Complete architecture and design decisions
- [Implementation Plan](../brain/implementation_plan.md) - Development roadmap

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For issues and questions:
- Check the [system design documentation](../brain/system_design.md)
- Review API documentation at `/docs`
- Open an issue on GitHub

## 🎯 Next Steps

1. **Set up S3 storage** for image uploads
2. **Configure email** for inquiry notifications
3. **Add more properties** to test the system
4. **Customize branding** and styling
5. **Deploy to production**

---

Built with ❤️ using FastAPI and Next.js
