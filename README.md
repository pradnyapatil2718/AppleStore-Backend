# 🐍 Apple Store – Backend

A RESTful backend application developed using Python and Django REST Framework to support the Apple Store e-commerce platform.

## 🌐 Live API

Backend: [Render Deployment](https://applestore-backend-nwgt.onrender.com)

## 🛠️ Technologies Used

- Python
- Django
- Django REST Framework
- MySQL-compatible TiDB Cloud
- Cloudinary
- REST APIs
- Git and GitHub

## ✨ Features

- Product management
- Category management
- Customer management
- Customer authentication
- Shopping cart management
- Order management
- Order details
- Payment-related APIs
- Database integration
- Product image storage using Cloudinary

## 🏗️ Architecture

React Frontend → Django REST Framework → TiDB Cloud

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_BACKEND_REPOSITORY_URL
```

### 2. Navigate to the project

```bash
cd AppleStore-Backend
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file and configure the following variables:

```env
SECRET_KEY=your-secret-key
DEBUG=False

TIDB_HOST=your-tidb-host
TIDB_PORT=4000
TIDB_USER=your-tidb-user
TIDB_PASSWORD=your-tidb-password
TIDB_DB_NAME=your-database-name
```

Never commit real credentials to GitHub.

### 7. Run database migrations

```bash
python manage.py migrate
```

### 8. Start the Django development server

```bash
python manage.py runserver
```

## 🔌 API Endpoints

| Module | Endpoint |
|---|---|
| Products | `/api/product/` |
| Categories | `/api/category/` |
| Customers | `/api/customer/` |
| Cart | `/api/cart/` |
| Orders | `/api/orders/` |
| Payments | `/api/payment/` |

## 🚀 Deployment

- Backend: Render
- Database: TiDB Cloud
- Image storage: Cloudinary

## 👩‍💻 Developer

**Pradnya Patil**

Full Stack Developer

GitHub: [@pradnyapatil2718](https://github.com/pradnyapatil2718)

---

⭐ Thank you for checking out this project!
