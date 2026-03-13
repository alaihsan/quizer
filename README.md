# Quizera - Quizizz Clone 🎮

A full-stack quiz application with live multiplayer features, built with FastAPI and Vue.js.

## 🚀 Tech Stack

### Backend
- **FastAPI** - Modern async Python web framework
- **SQLAlchemy (Async)** - Async ORM for database operations
- **SQLite** - Lightweight database (easy to switch to PostgreSQL)
- **JWT Auth** - Secure authentication
- **Pydantic** - Data validation

### Frontend
- **Vue 3** - Progressive JavaScript framework
- **Vite** - Lightning-fast build tool
- **Pinia** - Vue state management
- **Vue Router** - Client-side routing
- **Tailwind CSS** - Utility-first CSS framework
- **Axios** - HTTP client

## 📁 Project Structure

```
quizera/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry
│   │   ├── core/                # Config, DB, security
│   │   ├── models/              # SQLAlchemy models
│   │   ├── schemas/             # Pydantic schemas
│   │   ├── routers/             # API endpoints
│   │   └── services/            # Business logic
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── views/               # Page components
│   │   ├── components/          # Reusable components
│   │   ├── stores/              # Pinia stores
│   │   ├── router/              # Vue Router config
│   │   └── styles/              # Tailwind CSS
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## 🛠️ Setup & Installation

### Prerequisites
- Python 3.12+
- Node.js 18+
- npm or yarn

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Copy environment file
copy .env.example .env  # Windows
# cp .env.example .env  # Linux/Mac

# Run the server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: **http://localhost:8000**
API Docs (Swagger): **http://localhost:8000/docs**

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will be available at: **http://localhost:5173**

## 🎯 Features

### Implemented
- ✅ User registration and authentication (JWT)
- ✅ Quiz CRUD operations
- ✅ Question management with multiple answer types
- ✅ Beautiful Quizizz-style UI with gradients and animations
- ✅ Responsive design with Tailwind CSS
- ✅ Async database operations

### Coming Soon
- 🔄 Live multiplayer games with WebSocket
- 🔄 Game lobby and join codes
- 🔄 Real-time leaderboards
- 🔄 Power-ups and streaks
- 🔄 Quiz categories and search
- 🔄 User profiles and statistics

## 📝 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/register` | Register new user |
| POST | `/api/v1/auth/login` | Login user |
| GET | `/api/v1/auth/me` | Get current user |

### Users
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/users/me` | Get my profile |
| PUT | `/api/v1/users/me` | Update profile |

### Quizzes
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/quizzes` | List all quizzes |
| GET | `/api/v1/quizzes/my` | List my quizzes |
| GET | `/api/v1/quizzes/{id}` | Get quiz details |
| POST | `/api/v1/quizzes` | Create quiz |
| PUT | `/api/v1/quizzes/{id}` | Update quiz |
| DELETE | `/api/v1/quizzes/{id}` | Delete quiz |

## 🎨 UI Design

### Color Palette
- **Primary**: `#5B5FC7` (Purple)
- **Secondary**: `#FF6B6B` (Coral Red)
- **Accent**: `#4ECDC4` (Turquoise)
- **Success**: `#2ECC71` (Green)
- **Warning**: `#F9CA24` (Yellow)

### Typography
- Font Family: Nunito (body), Poppins (headings)
- Rounded corners and playful animations
- Gradient backgrounds

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests (coming soon)
cd frontend
npm test
```

## 📄 License

MIT License - feel free to use this project for learning or commercial purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

Made with ❤️ by Quizera Team
