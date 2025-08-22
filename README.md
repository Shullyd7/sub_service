# Django Subscription API

A simple API-based subscription service built with **Django** and **Django REST Framework (DRF)**.  
Each user can subscribe to a **Plan**, and each plan contains multiple **Features**.

---

## Features
- User authentication (only logged-in users can manage subscriptions).
- Create a new subscription.
- List all subscriptions of the logged-in user.
- Switch (change) a user's plan.
- Deactivate a subscription.
- Nested serializers: subscriptions return full plan details with features.
- Optimized queries using `select_related` and `prefetch_related`.
- Unit tests for all core subscription functionality.

---

## Tech Stack
- **Django 4.x**
- **Django REST Framework**
- **Pytest** (for testing)

---

## Installation

1. **Clone the repo**
   ```bash
   git clone https://github.com/Shullyd7/sub_service.git
   cd django-subscription-api


2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # macOS/Linux
   venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser**

   ```bash
   python manage.py createsuperuser
   ```

6. **Run the server**

   ```bash
   python manage.py runserver
   ```

---

## API Endpoints

| Method | Endpoint                          | Description                           |
| ------ | --------------------------------- | ------------------------------------- |
| POST   | `/subscriptions/`                 | Create a new subscription             |
| GET    | `/subscriptions/`                 | List user subscriptions (nested data) |
| PUT    | `/subscriptions/<id>/change/`     | Change a user's plan                  |
| PUT    | `/subscriptions/<id>/deactivate/` | Deactivate a subscription             |

**Example response:**

```json
{
  "id": 1,
  "start_date": "2025-07-29T13:00:00Z",
  "is_active": true,
  "plan": {
    "id": 2,
    "name": "Pro Plan",
    "features": [
      {"id": 1, "name": "Unlimited API Access"},
      {"id": 2, "name": "Priority Support"}
    ]
  }
}
```

---

## Running Tests

```bash
pytest
```
