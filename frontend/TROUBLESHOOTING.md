# Frontend Troubleshooting Guide

## Issue: "Not showing anything" / Blank Page

### Quick Checks

1. **Is the frontend server running?**
   ```powershell
   cd frontend
   npm run dev
   ```
   You should see: `Local: http://localhost:3000/`

2. **Open browser console (F12)**
   - Check for JavaScript errors
   - Look for red error messages

3. **Check if dependencies are installed**
   ```powershell
   cd frontend
   npm install
   ```

### Common Issues & Solutions

#### 1. Blank White Page

**Possible causes:**
- JavaScript error preventing render
- Missing dependencies
- API connection issue

**Solution:**
1. Open browser console (F12)
2. Check for errors
3. Verify backend is running on port 8000
4. Check network tab for failed API calls

#### 2. "Cannot find module" errors

**Solution:**
```powershell
cd frontend
rm -rf node_modules package-lock.json
npm install
```

#### 3. CORS Errors

**Symptoms:** Browser console shows CORS errors

**Solution:**
1. Install CORS package in backend:
   ```powershell
   pip install django-cors-headers
   ```
2. Restart Django server
3. Verify CORS settings in `ecommerce_backend/settings.py`

#### 4. API Connection Failed

**Symptoms:** Network errors in browser console

**Solution:**
1. Verify Django backend is running: `http://127.0.0.1:8000`
2. Test API directly: `http://127.0.0.1:8000/api/products/`
3. Check `.env` file has correct database settings

#### 5. Port Already in Use

**Symptoms:** Vite can't start on port 3000

**Solution:**
```powershell
# Kill process on port 3000 (Windows)
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Or change port in vite.config.js
```

### Debug Steps

1. **Check if frontend starts:**
   ```powershell
   cd frontend
   npm run dev
   ```

2. **Check browser console:**
   - Press F12
   - Look at Console tab
   - Look at Network tab

3. **Test API directly:**
   - Open: `http://127.0.0.1:8000/api/products/`
   - Should return JSON data

4. **Check if files exist:**
   ```powershell
   Test-Path frontend\src\App.jsx
   Test-Path frontend\src\main.jsx
   ```

### Quick Fix Commands

```powershell
# Reinstall dependencies
cd frontend
npm install

# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install

# Start fresh
npm run dev
```

### Still Not Working?

1. Share the browser console errors
2. Share the terminal output from `npm run dev`
3. Verify both servers are running:
   - Backend: `http://127.0.0.1:8000`
   - Frontend: `http://localhost:3000`

