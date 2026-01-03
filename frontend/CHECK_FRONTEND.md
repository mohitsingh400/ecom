# Frontend Not Showing? Quick Diagnostic

## Step 1: Check if Frontend Server is Running

Open a **NEW terminal** and run:
```powershell
cd C:\Users\Lenovo\Desktop\ecom\frontend
npm run dev
```

You should see:
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:3000/
```

## Step 2: Open Browser

1. Open your browser
2. Go to: **http://localhost:3000**
3. Press **F12** to open Developer Tools
4. Check the **Console** tab for errors

## Step 3: Common Issues

### Issue A: Blank White Page

**Check Console:**
- If you see red errors, share them
- Common errors:
  - "Cannot find module"
  - "CORS error"
  - "Network error"

**Quick Fix:**
```powershell
cd frontend
npm install
npm run dev
```

### Issue B: "Cannot GET /"

**This means:**
- Frontend server isn't running
- Wrong URL (should be http://localhost:3000)

**Fix:**
```powershell
cd frontend
npm run dev
```

### Issue C: API Errors

**Check:**
1. Is Django backend running? (http://127.0.0.1:8000)
2. Test API: Open http://127.0.0.1:8000/api/products/ in browser
3. Should see JSON data

## Step 4: Verify Setup

Run these commands:

```powershell
# Check if frontend folder exists
Test-Path frontend

# Check if node_modules exists
Test-Path frontend\node_modules

# Check if main files exist
Test-Path frontend\src\App.jsx
Test-Path frontend\src\main.jsx
```

## Step 5: Still Not Working?

**Share this information:**
1. What do you see in the browser? (blank page, error message, etc.)
2. What errors are in the browser console? (F12 → Console tab)
3. What does `npm run dev` output show?
4. Is the backend still running?

## Quick Test

Try accessing these URLs directly:
- Frontend: http://localhost:3000
- Backend API: http://127.0.0.1:8000/api/products/
- Django Admin: http://127.0.0.1:8000/admin

If backend API works but frontend doesn't, it's a frontend issue.
If backend API doesn't work, it's a backend issue.

