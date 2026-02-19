## Restaurant Booking Web App

This workspace contains a **Next.js frontend** and a **Django REST backend** for a restaurant booking application.

- **Frontend**: Next.js (TypeScript), app router, responsive layout, dynamic routing, and server-side rendering.
- **Backend**: Django + Django REST Framework, JWT authentication, and relational database models for bookings.

### Structure

- `backend/` – Django + DRF project (`restaurant_booking`) and app (`bookings`).
- `frontend/` – Next.js application.

### Quick start

#### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # On Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 0.0.0.0:8000
```

#### Frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend expects the backend at `http://localhost:8000`.



