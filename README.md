# 📚 Book Bill Generator

A modern web application for generating formatted Excel bills from book purchase data. This application converts Excel files containing book information into professional, multi-copy bills with automatic discount calculations.

## ✨ Features

- **Excel File Upload**: Upload `.xlsx` files containing book purchase data
- **Automatic Processing**: Calculates total prices, subtotals, discounts, and final totals
- **Multi-Copy Bills**: Generates 3 copies side-by-side (Retailer, Customer, Account Team)
- **Customizable Discount**: Set discount percentage (default: 10%)
- **Professional Formatting**: Beautiful, formatted Excel output with headers, borders, and styling
- **Modern Web UI**: Responsive React frontend with Bootstrap styling

## 📋 Required Excel Format

Your Excel file must contain the following columns:

- **Book Title** (required)
- **Author** (required)
- **Unit Price** (required, numeric)
- **Quantity** (required, numeric)

The application will automatically detect these columns (case-insensitive, whitespace-tolerant).

## 🛠️ Tech Stack

### Backend
- **Flask**: Python web framework
- **openpyxl**: Excel file processing and generation
- **flask-cors**: Cross-origin resource sharing support

### Frontend
- **React.js**: Modern JavaScript framework
- **Bootstrap 5**: Responsive CSS framework
- **Axios**: HTTP client for API requests

## 📦 Installation

### Prerequisites

- Python 3.10 or higher
- Node.js 16+ and npm (for frontend)
- Git (optional, for cloning)

### Backend Setup

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r ../requirements.txt
   ```

4. **Run the Flask server:**
   ```bash
   python app.py
   ```

   The backend will run on `http://localhost:5000`

### Frontend Setup

1. **Open a new terminal and navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

3. **Start the React development server:**
   ```bash
   npm start
   ```

   The frontend will run on `http://localhost:3000` and automatically open in your browser.

## 🚀 Usage

### 1. Prepare Your Excel File

Create an Excel file (`.xlsx`) with your book data:

| Book Title | Author | Unit Price | Quantity |
|------------|--------|------------|----------|
| Python Programming | John Doe | 45.99 | 5 |
| JavaScript Guide | Jane Smith | 32.50 | 3 |
| React Mastery | Bob Wilson | 55.00 | 2 |

### 2. Upload and Generate Bill

1. Open the web application at `http://localhost:3000`
2. Click "Choose File" and select your Excel file
3. Enter the discount percentage (default: 10%)
4. Click "Generate Bill"
5. Wait for processing (a loading spinner will appear)
6. Once complete, click "Download Bill" to save the generated file

### 3. Generated Bill Features

The generated Excel file (`[OriginalFilename]_Bill_With_Discount.xlsx`) contains:

- **Three copies** side-by-side:
  - **Retailer Copy** (Columns A-F)
  - **Customer Copy** (Columns I-N)
  - **Account Team Copy** (Columns Q-V)
- **Header section**: Bill title, date, and auto-generated bill number
- **Table**: All book details with formatted prices
- **Footer**: Subtotal, discount percentage, discount amount, and final total

## 📁 Project Structure

```
citybook_docs/
├── backend/
│   ├── app.py                 # Flask application
│   ├── uploads/               # Temporary upload storage (auto-created)
│   └── generated_bills/       # Generated bill files (auto-created)
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js             # Main React component
│   │   ├── App.css            # Styling
│   │   ├── index.js           # React entry point
│   │   └── index.css          # Global styles
│   └── package.json           # Node.js dependencies
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🔧 Configuration

### Backend Configuration

The Flask app can be configured in `backend/app.py`:

- **UPLOAD_FOLDER**: Temporary storage for uploaded files (default: `uploads/`)
- **GENERATED_BILLS_FOLDER**: Storage for generated bills (default: `generated_bills/`)
- **MAX_CONTENT_LENGTH**: Maximum file size (default: 16MB)

### Frontend Configuration

The React app is configured to proxy API requests to `http://localhost:5000` (see `package.json`).

For production, update the API base URL in `App.js` if your backend is hosted elsewhere.

## 🐛 Troubleshooting

### Backend Issues

1. **Port 5000 already in use:**
   - Change the port in `backend/app.py`: `app.run(debug=True, port=5001)`
   - Update the proxy in `frontend/package.json` to match

2. **Module not found errors:**
   - Ensure virtual environment is activated
   - Reinstall dependencies: `pip install -r requirements.txt`

3. **Permission errors:**
   - Ensure write permissions for `uploads/` and `generated_bills/` directories

### Frontend Issues

1. **Port 3000 already in use:**
   - React will prompt to use a different port automatically

2. **CORS errors:**
   - Ensure flask-cors is installed and CORS is enabled in `backend/app.py`

3. **API connection errors:**
   - Verify backend is running on port 5000
   - Check browser console for detailed error messages

### Excel File Issues

1. **"Missing required columns" error:**
   - Ensure your Excel file has headers: Book Title, Author, Unit Price, Quantity
   - Headers are case-insensitive and whitespace-tolerant

2. **"No valid book data found" error:**
   - Check that your data rows contain valid numeric values for Unit Price and Quantity
   - Ensure Book Title column is not empty

## 📝 API Endpoints

### `POST /upload`
Upload Excel file and generate bill.

**Request:**
- Content-Type: `multipart/form-data`
- Fields:
  - `file`: Excel file (.xlsx)
  - `discount`: Discount percentage (0-100)

**Response:**
```json
{
  "success": true,
  "message": "Bill generated successfully",
  "filename": "example_Bill_With_Discount.xlsx",
  "download_url": "/download/example_Bill_With_Discount.xlsx"
}
```

### `GET /download/<filename>`
Download generated bill file.

### `GET /health`
Health check endpoint.

## 🔒 Security Notes

- Uploaded files are automatically deleted after processing
- File extensions are validated to prevent malicious uploads
- Filenames are sanitized using `secure_filename()`
- Maximum file size is limited to 16MB

## 🚀 Deployment

### Backend (Flask)

For production deployment:

1. **Use a production WSGI server** (e.g., Gunicorn):
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

2. **Set environment variables:**
   - `FLASK_ENV=production`
   - Disable debug mode

3. **Host on platforms like:**
   - Heroku
   - Render
   - AWS Elastic Beanstalk
   - DigitalOcean App Platform

### Frontend (React)

1. **Build for production:**
   ```bash
   cd frontend
   npm run build
   ```

2. **Serve static files** using:
   - Nginx
   - Apache
   - Netlify
   - Vercel
   - GitHub Pages (with API proxy configuration)

## 📄 License

This project is provided as-is for educational and commercial use.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues or questions, please check the troubleshooting section or open an issue in the repository.

---

**Made with ❤️ for efficient book billing**

