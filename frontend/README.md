# E-Commerce Frontend

Modern React frontend for the E-Commerce application built with Vite, React Router, and Tailwind CSS.

## Features

- ✅ User Authentication (Login/Register)
- ✅ Product Browsing & Search
- ✅ Shopping Cart
- ✅ Checkout & Order Placement
- ✅ Order History
- ✅ User Profile
- ✅ Responsive Design
- ✅ JWT Token Management
- ✅ API Integration with Django Backend

## Tech Stack

- **React 18** - UI library
- **Vite** - Build tool and dev server
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **Tailwind CSS** - Utility-first CSS framework
- **React Toastify** - Toast notifications

## Setup Instructions

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Start Development Server

```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

### 3. Build for Production

```bash
npm run build
```

The production build will be in the `dist` folder.

## Project Structure

```
frontend/
├── src/
│   ├── components/       # Reusable components
│   │   ├── Navbar.jsx
│   │   └── ProtectedRoute.jsx
│   ├── contexts/         # React contexts
│   │   └── AuthContext.jsx
│   ├── pages/            # Page components
│   │   ├── Home.jsx
│   │   ├── Login.jsx
│   │   ├── Register.jsx
│   │   ├── Products.jsx
│   │   ├── ProductDetail.jsx
│   │   ├── Cart.jsx
│   │   ├── Checkout.jsx
│   │   ├── Orders.jsx
│   │   └── Profile.jsx
│   ├── services/         # API services
│   │   └── api.js
│   ├── App.jsx           # Main app component
│   ├── main.jsx          # Entry point
│   └── index.css         # Global styles
├── index.html
├── package.json
├── vite.config.js
└── tailwind.config.js
```

## API Configuration

The frontend is configured to connect to the Django backend at `http://127.0.0.1:8000`.

To change the backend URL, update `vite.config.js`:

```javascript
proxy: {
  '/api': {
    target: 'http://your-backend-url:8000',
    changeOrigin: true,
  }
}
```

And update `src/services/api.js`:

```javascript
const api = axios.create({
  baseURL: 'http://your-backend-url:8000',
  // ...
})
```

## Available Routes

- `/` - Home page
- `/products` - Product listing
- `/products/:id` - Product details
- `/login` - Login page
- `/register` - Registration page
- `/cart` - Shopping cart (protected)
- `/checkout` - Checkout page (protected)
- `/orders` - Order history (protected)
- `/profile` - User profile (protected)

## Authentication

The app uses JWT tokens for authentication. Tokens are stored in localStorage and automatically included in API requests. The `AuthContext` manages authentication state and provides:

- `login(username, password)` - Login user
- `register(userData)` - Register new user
- `logout()` - Logout user
- `isAuthenticated` - Authentication status
- `user` - Current user data

## Shopping Cart

The shopping cart is managed in the `AuthContext` and persists during the session. Cart items are stored in memory (not persisted to backend until checkout).

## Environment Variables

Create a `.env` file in the frontend directory if needed:

```env
VITE_API_URL=http://127.0.0.1:8000
```

## Troubleshooting

### CORS Issues

If you encounter CORS errors, make sure:
1. Django backend has CORS headers configured
2. Backend URL in `vite.config.js` matches your Django server
3. Django `ALLOWED_HOSTS` includes your frontend domain

### API Connection Issues

1. Verify Django backend is running on port 8000
2. Check browser console for API errors
3. Verify JWT tokens are being stored correctly

### Build Issues

```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

## Development Notes

- The app uses React Router v6
- All API calls go through the `api.js` service
- Protected routes require authentication
- Toast notifications for user feedback
- Responsive design works on mobile and desktop

