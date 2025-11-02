# Quick Start Guide

Get the Book Bill Generator up and running in 5 minutes!

## Step 1: Backend Setup (Terminal 1)

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (optional but recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r ../requirements.txt

# Run the server
python app.py
```

You should see: `Running on http://127.0.0.1:5000`

## Step 2: Frontend Setup (Terminal 2)

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies (first time only)
npm install

# Start React development server
npm start
```

The browser should automatically open at `http://localhost:3000`

## Step 3: Use the Application

1. **Prepare your Excel file** with columns:
   - Book Title
   - Author
   - Unit Price
   - Quantity

2. **Upload** your file in the web interface

3. **Set discount** percentage (default: 10%)

4. **Click "Generate Bill"**

5. **Download** the generated bill!

## Troubleshooting

### Backend won't start
- Make sure Python 3.10+ is installed: `python --version`
- Check if port 5000 is available
- Verify dependencies: `pip list`

### Frontend won't start
- Make sure Node.js is installed: `node --version`
- Try deleting `node_modules` and running `npm install` again
- Check if port 3000 is available

### Can't connect to backend
- Ensure backend is running on port 5000
- Check browser console for CORS errors
- Verify the proxy setting in `frontend/package.json`

## Example Excel File Structure

| Book Title | Author | Unit Price | Quantity |
|------------|--------|------------|----------|
| Python Guide | John Doe | 45.99 | 5 |
| JavaScript 101 | Jane Smith | 32.50 | 3 |

Save as `.xlsx` format (Excel 2007+)

---

That's it! You're ready to generate bills! 🎉

