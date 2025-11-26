# User Profile Management API

A complete FastAPI backend service providing user authentication and profile management with JWT-based security.

## Features

- ✅ User registration and authentication
- ✅ JWT token-based authorization
- ✅ Secure password hashing with bcrypt
- ✅ User profile management
- ✅ MySQL/MariaDB database with SQLAlchemy ORM
- ✅ Database migrations with Alembic
- ✅ Request/Response validation with Pydantic
- ✅ CORS support for Expo/React Native frontend
- ✅ Clean JSON error responses

## Technology Stack

- **Framework**: FastAPI 0.104.1
- **Database**: MySQL/MariaDB
- **ORM**: SQLAlchemy 2.0.23
- **Migrations**: Alembic 1.12.1
- **Authentication**: PyJWT (python-jose)
- **Password Hashing**: bcrypt (via passlib)
- **Validation**: Pydantic 2.5.0
- **Server**: Uvicorn

## Prerequisites

- Python 3.8 or higher
- MySQL 5.7+ or MariaDB 10.3+
- pip (Python package manager)

## MySQL Setup

### Option 1: Local MySQL Installation

**Windows:**
1. Download MySQL installer from [mysql.com](https://dev.mysql.com/downloads/installer/)
2. Run installer and choose "Developer Default"
3. Set root password during installation
4. MySQL should start automatically

**macOS (using Homebrew):**
```bash
brew install mysql
brew services start mysql
mysql_secure_installation
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install mysql-server
sudo systemctl start mysql
sudo mysql_secure_installation
```

### Option 2: Docker

```bash
docker run --name mysql-profile \
  -e MYSQL_ROOT_PASSWORD=yourpassword \
  -e MYSQL_DATABASE=user_profile_db \
  -p 3306:3306 \
  -d mysql:8.0
```

### Create Database

Connect to MySQL and create the database:

```bash
mysql -u root -p
```

Then in MySQL prompt:

```sql
CREATE DATABASE user_profile_db;
CREATE USER 'apiuser'@'localhost' IDENTIFIED BY 'your_secure_password';
GRANT ALL PRIVILEGES ON user_profile_db.* TO 'apiuser'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

## Installation

### 1. Clone or Navigate to Project

```bash
cd c:\Users\Adithyakrishnan\Desktop\intern\backend
```

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file:

```bash
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

Edit `.env` with your database credentials:

```env
DATABASE_URL=mysql+pymysql://apiuser:your_secure_password@localhost:3306/user_profile_db
JWT_SECRET=generate-a-very-secure-random-string-here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

**Generate a secure JWT secret:**

```bash
# Windows PowerShell
python -c "import secrets; print(secrets.token_urlsafe(32))"

# macOS/Linux
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 5. Run Database Migrations

```bash
alembic upgrade head
```

This will create the `users` table in your database.

## Running the Application

### Development Mode (with auto-reload)

```bash
uvicorn main:app --reload
```

The API will be available at: `http://localhost:8000`

### Production Mode

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Alternative (using main.py directly)

```bash
python main.py
```

## API Documentation

Once running, visit:
- **Interactive API Docs (Swagger)**: http://localhost:8000/docs
- **Alternative Docs (ReDoc)**: http://localhost:8000/redoc

## API Endpoints

### Authentication

#### POST /auth/signup
Register a new user.

**Request:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepass123"
}
```

**Response:** `201 Created`
```json
{
  "message": "User created"
}
```

**Validation:**
- Email must be valid format
- Password must be at least 6 characters
- Name must be at least 2 characters
- Email must be unique

---

#### POST /auth/login
Authenticate and receive JWT token.

**Request:**
```json
{
  "email": "john@example.com",
  "password": "securepass123"
}
```

**Response:** `200 OK`
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

---

### Profile Management

All profile endpoints require authentication. Include the JWT token in the Authorization header:

```
Authorization: Bearer <your-token-here>
```

#### GET /profile/me
Get current user's profile.

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "bio": "Software developer"
}
```

---

#### PUT /profile/me
Update current user's profile.

**Request:**
```json
{
  "name": "John Smith",
  "bio": "Full-stack developer"
}
```

Both fields are optional. You can update just name, just bio, or both.

**Response:** `200 OK`
```json
{
  "message": "Profile updated"
}
```

---

### Health Check

#### GET /
Check if API is running.

**Response:** `200 OK`
```json
{
  "message": "User Profile Management API",
  "version": "1.0.0",
  "status": "running"
}
```

## Project Structure

```
backend/
├── alembic/                    # Database migrations
│   ├── versions/
│   │   └── 001_initial_migration.py
│   ├── env.py                  # Alembic environment
│   └── script.py.mako          # Migration template
├── routes/                     # API route handlers
│   ├── auth.py                 # Authentication routes
│   └── profile.py              # Profile routes
├── alembic.ini                 # Alembic configuration
├── auth.py                     # Authentication utilities
├── config.py                   # Application configuration
├── database.py                 # Database setup
├── main.py                     # FastAPI application
├── models.py                   # SQLAlchemy models
├── schemas.py                  # Pydantic schemas
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
└── README.md                   # This file
```

## Security Considerations

### Password Security
- Passwords are hashed using bcrypt with 12 rounds
- Plain-text passwords are never stored
- Password minimum length: 6 characters

### JWT Tokens
- Tokens expire after 1 hour (configurable)
- Tokens include user_id in payload
- Signed with HS256 algorithm
- Secret key should be cryptographically random

### CORS Configuration
- Currently allows all origins (`*`) for development
- **IMPORTANT**: In production, update `main.py` to allow only specific origins:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Database Security
- Use strong database passwords
- Create dedicated database user with minimal privileges
- Use environment variables for sensitive configuration
- Never commit `.env` file to version control

## Testing the API

### Using curl

**Signup:**
```bash
curl -X POST http://localhost:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Test User\",\"email\":\"test@example.com\",\"password\":\"test123\"}"
```

**Login:**
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"test@example.com\",\"password\":\"test123\"}"
```

**Get Profile:**
```bash
curl -X GET http://localhost:8000/profile/me \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

**Update Profile:**
```bash
curl -X PUT http://localhost:8000/profile/me \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Updated Name\",\"bio\":\"New bio\"}"
```

### Using Postman

1. Import endpoints or use the interactive docs at `/docs`
2. For protected endpoints, add Authorization header: `Bearer <token>`
3. Test the complete flow: signup → login → get profile → update profile

## Database Migrations

### Create New Migration

After modifying models, create a new migration:

```bash
alembic revision --autogenerate -m "description of changes"
```

### Apply Migrations

```bash
alembic upgrade head
```

### Rollback Migration

```bash
alembic downgrade -1  # Rollback one step
alembic downgrade base  # Rollback all migrations
```

### Check Current Migration

```bash
alembic current
```

## Troubleshooting

### Database Connection Error

**Error:** `Can't connect to MySQL server`

**Solutions:**
- Verify MySQL is running: `mysql -u root -p`
- Check DATABASE_URL in `.env` has correct credentials
- Ensure database exists: `SHOW DATABASES;` in MySQL
- Check firewall isn't blocking port 3306

### Import Error: No module named 'X'

**Solution:**
```bash
pip install -r requirements.txt
```

### Alembic Migration Fails

**Error:** `Target database is not up to date`

**Solution:**
```bash
alembic stamp head  # Mark current state
alembic upgrade head  # Apply migrations
```

### JWT Decode Error

**Error:** `Could not validate credentials`

**Solutions:**
- Verify JWT_SECRET in `.env` matches the one used to create token
- Check token hasn't expired (1-hour default)
- Ensure Authorization header format: `Bearer <token>`

### CORS Error from Frontend

**Solution:**
- Verify backend is running on expected port
- Check CORS configuration in `main.py`
- Ensure frontend is making requests to correct URL

## Development Tips

### Enable SQL Query Logging

In `database.py`, change:
```python
engine = create_engine(settings.DATABASE_URL, echo=True)
```

### Hot Reload

Run with `--reload` flag during development:
```bash
uvicorn main:app --reload
```

### Check Database Tables

```sql
USE user_profile_db;
SHOW TABLES;
DESCRIBE users;
SELECT * FROM users;
```

## Environment Variables Reference

| Variable | Description | Example |
|----------|-------------|---------|
| `DATABASE_URL` | MySQL connection string | `mysql+pymysql://user:pass@localhost:3306/dbname` |
| `JWT_SECRET` | Secret key for JWT signing | Random 32+ character string |
| `JWT_ALGORITHM` | JWT algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time | `60` |

## License

This project is provided as-is for educational and development purposes.

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review API documentation at `/docs`
3. Verify all environment variables are set correctly
4. Check database connection and migrations

---

**Happy Coding! 🚀**
