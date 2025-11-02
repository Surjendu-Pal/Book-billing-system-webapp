# 🚀 Running in VS Code - Step by Step

## Prerequisites Check
✅ Python 3.10+ installed  
✅ Node.js 16+ installed  
✅ VS Code installed

---

## 📝 Step-by-Step Instructions

### Step 1: Open Project in VS Code
1. Open VS Code
2. Click **File → Open Folder**
3. Select the `citybook_docs` folder
4. Wait for VS Code to load the project

### Step 2: Open Two Terminals in VS Code
VS Code makes this easy! You need **2 terminals** running simultaneously:

**Option A - Split Terminal:**
1. Press `` Ctrl + ` `` (backtick) to open terminal
2. Click the **split terminal icon** (⊞) in the terminal toolbar, OR
3. Press `` Ctrl + Shift + ` `` to create a new terminal

**Option B - New Terminal:**
1. Go to **Terminal → New Terminal** (or `` Ctrl + Shift + ` ``)
2. You'll have Terminal 1 and Terminal 2

---

### Step 3: Terminal 1 - Start Backend (Flask)

**In Terminal 1**, type:

```powershell
cd backend
python app.py
```

**You should see:**
```
 * Running on http://127.0.0.1:5000
```

✅ **Leave this terminal running!** Don't close it.

---

### Step 4: Terminal 2 - Start Frontend (React)

**In Terminal 2**, type:

```powershell
cd frontend
npm install
```

*(This installs dependencies - only needed first time)*

Then run:
```powershell
npm start
```

**You should see:**
```
Compiled successfully!
You can now view book-bill-generator-frontend in the browser.
  Local: http://localhost:3000
```

✅ **Leave this terminal running!** Browser will open automatically.

---

### Step 5: Use the App! 🎉

1. Browser should automatically open to `http://localhost:3000`
2. If not, manually open: `http://localhost:3000`
3. Upload your Excel file and generate bills!

---

## 🔧 VS Code Tips

### Quick Terminal Access
- `` Ctrl + ` `` - Toggle terminal
- `` Ctrl + Shift + ` `` - New terminal
- `` Ctrl + Shift + 5 `` - Split terminal

### Running Multiple Terminals
- **Terminal 1** (Backend): Flask server on port 5000
- **Terminal 2** (Frontend): React app on port 3000

### Stopping Servers
- Press `Ctrl + C` in the terminal to stop each server
- Stop backend first, then frontend

---

## ⚠️ Common Issues in VS Code

### "Port 5000 already in use"
**Solution:** Find what's using port 5000:
```powershell
netstat -ano | findstr :5000
```
Then kill the process or change port in `backend/app.py`

### "npm is not recognized"
**Solution:** Install Node.js from nodejs.org, then restart VS Code

### "python is not recognized"
**Solution:** 
1. Install Python from python.org
2. Or use `py` instead of `python`:
   ```powershell
   py app.py
   ```

### Terminal keeps closing
**Solution:** Don't run `python app.py && npm start` - use separate terminals!

---

## 🎯 Quick Reference

**Terminal 1 (Backend):**
```powershell
cd backend
python app.py
```

**Terminal 2 (Frontend):**
```powershell
cd frontend
npm install    # First time only
npm start
```

**Both must be running at the same time!**

---

That's it! Your app should be running! 🚀

