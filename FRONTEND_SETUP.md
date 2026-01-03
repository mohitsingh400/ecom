# Frontend Setup Guide

## Complete E-Commerce Application

This project now includes both **Django Backend** and **React Frontend**.

## Quick Start

### 1. Backend Setup (Django)

```bash
# Install backend dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start Django server
python manage.py runserver
```

Backend will run on: `http://127.0.0.1:8000`

### 2. Frontend Setup (React)

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will run on: `http://localhost:3000`

## Project Structure

```
ecom/
├── ecommerce_backend/     # Django backend
├── users/                 # User management app
├── products/             # Products app
├── inventory/            # Inventory app
├── orders/               # Orders app
├── payments/            # Payments app
├── frontend/             # React frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── pages/       # Page components
│   │   ├── contexts/    # React contexts
│   │   └── services/    # API services
│   └── package.json
├── requirements.txt      # Python dependencies
└── manage.py
```

## Features

### Backend (Django REST API)
- ✅ User authentication with JWT
- ✅ Product management
- ✅ Inventory tracking
- ✅ Order processing
- ✅ Payment simulation
- ✅ CORS enabled for frontend

### Frontend (React)
- ✅ User registration & login
- ✅ Product browsing & search
- ✅ Shopping cart
- ✅ Checkout & order placement
- ✅ Order history
- ✅ User profile
- ✅ Responsive design

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register user
- `POST /api/auth/login/` - Login
- `POST /api/auth/refresh/` - Refresh token

### Products
- `GET /api/products/` - List products
- `GET /api/products/<id>/` - Product details

### Inventory
- `GET /api/inventory/` - List inventory
- `GET /api/inventory/check/<product_id>/<region>/` - Check stock

### Orders
- `GET /api/orders/` - List user orders
- `POST /api/orders/create/` - Create order
- `GET /api/orders/<id>/` - Order details

### Payments
- `POST /api/payments/simulate/` - Simulate payment
- `GET /api/payments/status/<order_id>/` - Payment status

## Running Both Servers

### Option 1: Separate Terminals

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

## Configuration

### Backend CORS

CORS is already configured in `settings.py` to allow requests from:
- `http://localhost:3000`
- `http://127.0.0.1:3000`

To add more origins, edit `CORS_ALLOWED_ORIGINS` in `ecommerce_backend/settings.py`.

### Frontend API URL

The frontend is configured to connect to `http://127.0.0.1:8000` by default.

To change it, update:
1. `frontend/vite.config.js` - proxy target
2. `frontend/src/services/api.js` - baseURL

## Testing the Application

1. **Start Backend:**
   ```bash
   python manage.py runserver
   ```

2. **Start Frontend:**
   ```bash
   cd frontend
   npm run dev
   ```

3. **Open Browser:**
   Navigate to `http://localhost:3000`

4. **Test Flow:**
   - Register a new account
   - Browse products
   - Add items to cart
   - Checkout and place order
   - View order history

## Troubleshooting

### CORS Errors

If you see CORS errors:
1. Verify `django-cors-headers` is installed: `pip install django-cors-headers`
2. Check `CORS_ALLOWED_ORIGINS` in `settings.py`
3. Restart Django server after changes

### API Connection Issues

1. Verify Django server is running on port 8000
2. Check browser console for errors
3. Verify API URL in `frontend/src/services/api.js`

### Frontend Build Issues

```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Database Connection

Make sure:
1. MySQL is running
2. `.env` file has correct database credentials
3. Database `ecommerce_db` exists

## Production Deployment

### Backend
- Set `DEBUG=False` in `.env`
- Configure proper `ALLOWED_HOSTS`
- Use production WSGI server (gunicorn/uwsgi)
- Set up reverse proxy (nginx)

### Frontend
```bash
cd frontend
npm run build
```
Deploy the `dist` folder to a static file server or CDN.

## Next Steps

1. Add more products via Django admin
2. Configure inventory levels
3. Customize frontend styling
4. Add more features (reviews, wishlist, etc.)

## Support

For issues or questions:
- Check `README.md` for backend setup
- Check `frontend/README.md` for frontend details
- Review error messages in browser console and Django logs

