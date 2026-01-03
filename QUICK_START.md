# Quick Start Guide

## ✅ Backend is Running!

Your Django backend is successfully running at: **http://127.0.0.1:8000/**

## Next Steps

### 1. Start the Frontend

Open a **new terminal/PowerShell window** and run:

```powershell
cd C:\Users\Lenovo\Desktop\ecom\frontend
npm install
npm run dev
```

Or use the helper script:
```powershell
.\start_frontend.ps1
```

The frontend will start at: **http://localhost:3000**

### 2. Access the Application

Once both servers are running:
- **Frontend**: http://localhost:3000
- **Backend API**: http://127.0.0.1:8000
- **Django Admin**: http://127.0.0.1:8000/admin

### 3. Test the Application

1. **Register a new account** at http://localhost:3000/register
2. **Browse products** at http://localhost:3000/products
3. **Add items to cart** and checkout
4. **View your orders** in the Orders page

## Running Both Servers

### Option 1: Two Terminal Windows

**Terminal 1 (Backend - Already Running):**
```powershell
python manage.py runserver
```

**Terminal 2 (Frontend):**
```powershell
cd frontend
npm run dev
```

### Option 2: Background Processes

Keep the backend running in the current terminal, and open a new terminal for the frontend.

## First Time Setup

If you haven't installed frontend dependencies yet:

```powershell
cd frontend
npm install
```

This will install all React dependencies (may take a few minutes).

## Troubleshooting

### Frontend won't start
- Make sure Node.js is installed: `node --version`
- Install dependencies: `cd frontend && npm install`
- Check if port 3000 is available

### CORS Errors
- Make sure `django-cors-headers` is installed: `pip install django-cors-headers`
- Restart Django server after installing

### API Connection Issues
- Verify backend is running on port 8000
- Check browser console for errors
- Verify `.env` file has correct database settings

## Admin Panel

Access Django admin to add products:
1. Go to: http://127.0.0.1:8000/admin
2. Login with superuser credentials
3. Add products, inventory, etc.

## Notes

- The `pkg_resources` warning is harmless (deprecation warning from JWT library)
- Backend must be running for frontend to work
- Both servers can run simultaneously
- Frontend automatically connects to backend API

## Need Help?

- Check `README.md` for detailed documentation
- Check `FRONTEND_SETUP.md` for frontend details
- Review error messages in browser console
