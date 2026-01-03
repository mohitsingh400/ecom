# E-Commerce Full Stack Application

A complete, production-ready e-commerce platform with **Django REST Framework backend** and **React frontend**, featuring MySQL database, JWT authentication, and a modern responsive UI.

## 🚀 Features

### Backend (Django REST API)
- ✅ User authentication with JWT tokens
- ✅ Product catalog management
- ✅ Inventory tracking by region
- ✅ Order processing
- ✅ Payment simulation
- ✅ CORS enabled for frontend integration
- ✅ Django admin panel

### Frontend (React)
- ✅ User registration & login
- ✅ Product browsing with filters
- ✅ Shopping cart functionality
- ✅ Checkout & order placement
- ✅ Order history
- ✅ User profile management
- ✅ Responsive design (mobile & desktop)
- ✅ Real-time notifications

## 🛠️ Tech Stack

### Backend
- **Python 3.8+**
- **Django 4.2.7**
- **Django REST Framework 3.14.0**
- **MySQL** (pymysql for Windows compatibility)
- **JWT Authentication** (djangorestframework-simplejwt)
- **CORS Headers** (django-cors-headers)
- **Environment Variables** (python-dotenv)

### Frontend
- **React 18**
- **Vite** (Build tool)
- **React Router** (Navigation)
- **Axios** (HTTP client)
- **Tailwind CSS** (Styling)
- **React Toastify** (Notifications)

## 📁 Project Structure

```
ecom/
│
├── ecommerce_backend/          # Django project
│   ├── settings.py            # Django settings (MySQL, JWT, CORS)
│   ├── urls.py                # Main URL routing
│   ├── wsgi.py
│   └── asgi.py
│
├── users/                      # User management app
│   ├── models.py              # Custom User model
│   ├── serializers.py
│   ├── views.py               # Register, Login, Profile
│   ├── urls.py
│   └── admin.py
│
├── products/                   # Product catalog app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py               # List, Retrieve products
│   ├── urls.py
│   └── admin.py
│
├── inventory/                  # Inventory management app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py               # Stock checking
│   ├── urls.py
│   └── admin.py
│
├── orders/                     # Order management app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py               # Create, List, Status orders
│   ├── urls.py
│   └── admin.py
│
├── payments/                   # Payment processing app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py               # Simulate payments
│   ├── urls.py
│   └── admin.py
│
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── components/        # Reusable components
│   │   │   ├── Navbar.jsx
│   │   │   └── ProtectedRoute.jsx
│   │   ├── pages/             # Page components
│   │   │   ├── Home.jsx
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   ├── Products.jsx
│   │   │   ├── ProductDetail.jsx
│   │   │   ├── Cart.jsx
│   │   │   ├── Checkout.jsx
│   │   │   ├── Orders.jsx
│   │   │   └── Profile.jsx
│   │   ├── contexts/          # React contexts
│   │   │   └── AuthContext.jsx
│   │   ├── services/          # API services
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
│
├── manage.py
├── requirements.txt
├── .env                        # Environment variables (create this)
└── README.md
```

## 🗄️ Database Schema

### Tables

1. **users** - User accounts (user_id, username, email, region, user_type, created_at)
2. **products** - Product catalog (product_id, name, price, region, created_at)
3. **inventory** - Stock levels (product_id FK, region, stock_level, updated_at)
4. **orders** - Customer orders (order_id, user_id FK, product_id FK, region, order_value, order_status, created_at)
5. **payments** - Payment transactions (payment_id, order_id FK, payment_method, amount, payment_status, transaction_id)

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+**
- **Node.js 16+** and npm
- **MySQL Server 5.7+** or 8.0+
- **Git** (optional)

### Step 1: Database Setup

```sql
-- Connect to MySQL
mysql -u root -p

-- Create database
CREATE DATABASE ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Exit MySQL
EXIT;
```

### Step 2: Backend Setup

```bash
# Install Python dependencies
pip install -r requirements.txt

# Create .env file (see below for template)
# Edit .env with your MySQL credentials

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start Django server
python manage.py runserver
```

Backend will run on: **http://127.0.0.1:8000**

### Step 3: Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will run on: **http://localhost:3000**

### Step 4: Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://127.0.0.1:8000
- **Django Admin**: http://127.0.0.1:8000/admin

## ⚙️ Configuration

### Environment Variables (.env)

Create a `.env` file in the project root:

```env
# Django Settings
SECRET_KEY=your-secret-key-here-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# MySQL Database Configuration
DB_NAME=ecommerce_db
DB_USER=root
DB_PASSWORD=your-mysql-password
DB_HOST=localhost
DB_PORT=3306

# JWT Settings
JWT_ACCESS_TOKEN_LIFETIME=60
JWT_REFRESH_TOKEN_LIFETIME=1440
```

**Important:** Replace `DB_PASSWORD` with your actual MySQL root password.

### CORS Configuration

CORS is already configured in `settings.py` to allow requests from:
- `http://localhost:3000`
- `http://127.0.0.1:3000`

To add more origins, edit `CORS_ALLOWED_ORIGINS` in `ecommerce_backend/settings.py`.

## 📡 API Endpoints

### Authentication (Public)

- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login and get JWT tokens
- `POST /api/auth/refresh/` - Refresh access token

### Users (Protected)

- `GET /api/users/profile/` - Get current user profile

### Products (Public)

- `GET /api/products/` - List all products (filter: `?region=US`)
- `GET /api/products/<product_id>/` - Get product details

### Inventory (Protected)

- `GET /api/inventory/` - List inventory (filter: `?region=US&product_id=1`)
- `GET /api/inventory/check/<product_id>/<region>/` - Check stock level (Public)

### Orders (Protected)

- `GET /api/orders/` - List user's orders
- `POST /api/orders/create/` - Create new order
- `GET /api/orders/<order_id>/` - Get order details
- `GET /api/orders/<order_id>/status/` - Get order status

### Payments (Protected)

- `POST /api/payments/simulate/` - Simulate payment for order
- `GET /api/payments/status/<order_id>/` - Get payment status
- `PATCH /api/payments/update/<payment_id>/` - Update payment status

## 🎨 Frontend Routes

- `/` - Home page
- `/products` - Product listing
- `/products/:id` - Product details
- `/login` - Login page
- `/register` - Registration page
- `/cart` - Shopping cart (protected)
- `/checkout` - Checkout page (protected)
- `/orders` - Order history (protected)
- `/profile` - User profile (protected)

## 🔐 Security Features

- ✅ JWT-based authentication
- ✅ Password validation
- ✅ Environment variables for secrets
- ✅ Protected endpoints (IsAuthenticated)
- ✅ CORS configuration
- ✅ Token refresh mechanism
- ✅ Secure password storage

## 🧪 Testing

### Backend Tests

```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test users
python manage.py test orders
```

### Frontend

The frontend uses Vite's built-in development server with hot module replacement for instant updates during development.

## 🚢 Running Both Servers

### Option 1: Two Terminal Windows (Recommended)

**Terminal 1 (Backend):**
```bash
python manage.py runserver
```

**Terminal 2 (Frontend):**
```bash
cd frontend
npm run dev
```

### Option 2: Background Processes

**Windows PowerShell:**
```powershell
# Start backend
Start-Process python -ArgumentList "manage.py runserver"

# Start frontend
cd frontend
Start-Process npm -ArgumentList "run dev"
```

## 📝 Usage Examples

### 1. Register a User (via Frontend)

1. Navigate to http://localhost:3000/register
2. Fill in the registration form
3. Submit to create account

### 2. Browse Products

1. Go to http://localhost:3000/products
2. Filter by region if needed
3. Click "View Details" or "Add to Cart"

### 3. Place an Order

1. Add products to cart
2. Go to Cart page
3. Click "Proceed to Checkout"
4. Select region and place order

### 4. View Orders

1. Navigate to Orders page (requires login)
2. View all your past orders
3. Check order status

## 🐛 Troubleshooting

### Backend Issues

#### MySQL Connection Error
- Verify MySQL is running
- Check `.env` file has correct credentials
- Ensure database exists: `SHOW DATABASES;`

#### Migration Errors
```bash
# Reset migrations (CAUTION: deletes data)
python manage.py migrate --run-syncdb
```

#### CORS Errors
- Install: `pip install django-cors-headers`
- Restart Django server
- Verify `CORS_ALLOWED_ORIGINS` in `settings.py`

### Frontend Issues

#### Blank Page / Not Loading
1. Check browser console (F12) for errors
2. Verify frontend server is running: `npm run dev`
3. Check if backend is running on port 8000
4. Verify API connection in Network tab

#### Dependencies Not Installing
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

#### Port Already in Use
- Change port in `vite.config.js` or kill process on port 3000

### Common Solutions

1. **Clear browser cache** and hard refresh (Ctrl+Shift+R)
2. **Restart both servers** (backend and frontend)
3. **Check console errors** in browser (F12)
4. **Verify database connection** in `.env` file
5. **Check network tab** for failed API calls

## 📚 Additional Documentation

- `FRONTEND_SETUP.md` - Detailed frontend setup guide
- `frontend/README.md` - Frontend-specific documentation
- `frontend/TROUBLESHOOTING.md` - Frontend troubleshooting guide
- `QUICK_START.md` - Quick start instructions

## 🏭 Production Deployment

### Backend

1. Set `DEBUG=False` in `.env`
2. Generate a strong `SECRET_KEY`
3. Configure proper `ALLOWED_HOSTS`
4. Use production WSGI server (gunicorn/uwsgi)
5. Set up reverse proxy (nginx)
6. Configure static files serving
7. Enable HTTPS
8. Set up proper logging

### Frontend

```bash
cd frontend
npm run build
```

Deploy the `dist` folder to a static file server or CDN.

## 📦 Dependencies

### Backend (requirements.txt)
- Django==4.2.7
- djangorestframework==3.14.0
- djangorestframework-simplejwt==5.3.0
- django-cors-headers==4.3.1
- pymysql==1.1.0
- python-dotenv==1.0.0

### Frontend (package.json)
- react, react-dom
- react-router-dom
- axios
- react-toastify
- tailwindcss
- vite

## 🤝 Contributing

This is a complete e-commerce application ready for customization and extension.

## 📄 License

This project is built for educational/production use.

## 🎯 Next Steps

1. Add products via Django admin panel
2. Configure inventory levels
3. Customize frontend styling
4. Add more features (reviews, wishlist, etc.)
5. Deploy to production

---

**Happy Coding! 🚀**
