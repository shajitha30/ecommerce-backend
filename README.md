# ecommerce_backend — Django REST API

A production-ready Django backend that powers your React frontend running on `http://localhost:3000`.

---

## Project Structure

```
ecommerce_backend/
├── ecommerce_backend/       # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── users/                   # Auth app (signup, login, profile)
│   ├── models.py            # CustomUser (unique email)
│   ├── serializers.py       # Validation: unique email/username, min password length
│   ├── views.py
│   └── urls.py
├── products/                # Products & landing page app
│   ├── models.py            # Category, Product
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── management/
│       └── commands/
│           └── seed_products.py   # Optional seed data
├── manage.py
├── requirements.txt
└── README.md
```

---

## Quick Start

### 1 — Create and activate a virtual environment

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 2 — Install dependencies

```bash
pip install -r requirements.txt
```

### 3 — Run migrations

```bash
python manage.py migrate
```

### 4 — (Optional) Seed example products

```bash
python manage.py seed_products
```

Add `--clear` to wipe existing data before seeding:

```bash
python manage.py seed_products --clear
```

### 5 — Create a superuser (for Django Admin)

```bash
python manage.py createsuperuser
```

### 6 — Start the development server

```bash
python manage.py runserver
```

The API is now live at `http://localhost:8000`.  
Django Admin is available at `http://localhost:8000/admin/`.

---

## API Reference

### Authentication endpoints — `/api/users/`

| Method | URL | Auth | Description |
|--------|-----|------|-------------|
| POST | `/api/users/signup/` | None | Register a new user |
| POST | `/api/users/login/` | None | Login → returns JWT tokens |
| POST | `/api/users/logout/` | Bearer | Invalidate refresh token |
| GET | `/api/users/profile/` | Bearer | Authenticated user profile |
| POST | `/api/users/token/refresh/` | None | Refresh access token |

---

#### POST `/api/users/signup/`

**Request body:**
```json
{
  "username": "jane_doe",
  "email": "jane@example.com",
  "password": "securepass123",
  "password_confirm": "securepass123"
}
```

**Validations:**
- `username` — must be unique (case-insensitive)
- `email` — must be unique (case-insensitive), stored lowercase
- `password` — minimum 8 characters
- `password_confirm` — must match `password`

**Success response `201`:**
```json
{
  "message": "Account created successfully.",
  "user": { "id": 1, "username": "jane_doe", "email": "jane@example.com" },
  "tokens": {
    "access": "<access_token>",
    "refresh": "<refresh_token>"
  }
}
```

---

#### POST `/api/users/login/`

**Request body:**
```json
{
  "username": "jane_doe",
  "password": "securepass123"
}
```

**Success response `200`:**
```json
{
  "access": "<access_token>",
  "refresh": "<refresh_token>"
}
```

---

#### GET `/api/users/profile/`

**Headers:**
```
Authorization: Bearer <access_token>
```

**Success response `200`:**
```json
{
  "id": 1,
  "username": "jane_doe",
  "email": "jane@example.com",
  "date_joined": "2025-01-01T10:00:00Z"
}
```

---

#### POST `/api/users/token/refresh/`

**Request body:**
```json
{ "refresh": "<refresh_token>" }
```

**Success response `200`:**
```json
{ "access": "<new_access_token>" }
```

---

### Product endpoints — `/api/products/`

| Method | URL | Auth | Description |
|--------|-----|------|-------------|
| GET | `/api/products/landing/` | None | Landing page data + featured products |
| GET | `/api/products/` | None | List all active products |
| GET | `/api/products/<id>/` | None | Single product detail |
| GET | `/api/products/categories/` | None | List all categories |

---

#### GET `/api/products/landing/`

```json
{
  "welcome_message": "Welcome to our store! Discover our latest products.",
  "total_products": 12,
  "featured_products": [ /* up to 6 Product objects */ ]
}
```

---

#### GET `/api/products/`

Supports optional query parameters:

| Param | Example | Description |
|-------|---------|-------------|
| `search` | `?search=keyboard` | Search name & description |
| `ordering` | `?ordering=price` | Sort by field (`-price` = descending) |
| `category` | `?category=1` | Filter by category ID |

---

## Connecting from React

### Signup example

```js
const res = await fetch('http://localhost:8000/api/users/signup/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ username, email, password, password_confirm: password }),
});
const data = await res.json();
localStorage.setItem('access', data.tokens.access);
localStorage.setItem('refresh', data.tokens.refresh);
```

### Login example

```js
const res = await fetch('http://localhost:8000/api/users/login/', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ username, password }),
});
const data = await res.json();
localStorage.setItem('access', data.access);
localStorage.setItem('refresh', data.refresh);
```

### Authenticated request example

```js
const res = await fetch('http://localhost:8000/api/users/profile/', {
  headers: { Authorization: `Bearer ${localStorage.getItem('access')}` },
});
```

### Landing page example

```js
const res = await fetch('http://localhost:8000/api/products/landing/');
const { welcome_message, featured_products } = await res.json();
```

---

## Security notes

- Passwords are **hashed** using Django's default PBKDF2-SHA256.
- JWT access tokens expire after **60 minutes**; refresh tokens after **7 days**.
- CORS is configured to allow only `http://localhost:3000` (add your production domain in `settings.py` → `CORS_ALLOWED_ORIGINS`).
- Change `SECRET_KEY` to a long random value in production and load it from an environment variable.
- Set `DEBUG = False` in production.
