"""
Flask backend for Book Bill Generator
Handles Excel file upload, processing, and bill generation
"""
import os
from datetime import datetime
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from werkzeug.utils import secure_filename
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Configuration
UPLOAD_FOLDER = 'uploads'
GENERATED_BILLS_FOLDER = 'generated_bills'
ALLOWED_EXTENSIONS = {'xlsx'}

# Create necessary directories
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(GENERATED_BILLS_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['GENERATED_BILLS_FOLDER'] = GENERATED_BILLS_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size


def allowed_file(filename):
    """Check if file has allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def validate_headers(ws):
    """
    Validate that required columns exist in the Excel file
    Returns: (is_valid, missing_columns)
    """
    required_columns = ['Book Title', 'Author', 'Unit Price', 'Quantity']
    
    # Read first row as headers
    headers = []
    for cell in ws[1]:
        headers.append(cell.value if cell.value else '')
    
    # Normalize headers (remove extra spaces, case insensitive)
    normalized_headers = [str(h).strip().lower() if h else '' for h in headers]
    required_lower = [col.strip().lower() for col in required_columns]
    
    missing = []
    for req in required_lower:
        if req not in normalized_headers:
            missing.append(req)
    
    return len(missing) == 0, missing


def find_column_indices(ws):
    """
    Find the column indices for required fields
    Returns: dict with column indices (1-indexed)
    """
    headers = []
    for cell in ws[1]:
        headers.append(cell.value if cell.value else '')
    
    normalized_headers = [str(h).strip().lower() if h else '' for h in headers]
    
    indices = {}
    required_columns = {
        'book title': 'book_title',
        'author': 'author',
        'unit price': 'unit_price',
        'quantity': 'quantity'
    }
    
    for i, header in enumerate(normalized_headers, start=1):
        if header in required_columns:
            indices[required_columns[header]] = i
    
    return indices


def process_excel_data(file_path):
    """
    Process Excel file and extract book data
    Returns: list of dictionaries with book information
    """
    wb = openpyxl.load_workbook(file_path)
    ws = wb.active
    
    # Validate headers
    is_valid, missing = validate_headers(ws)
    if not is_valid:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    
    # Find column indices
    col_indices = find_column_indices(ws)
    
    books = []
    # Start from row 2 (skip header row)
    for row_num in range(2, ws.max_row + 1):
        book_title = ws.cell(row=row_num, column=col_indices['book_title']).value
        author = ws.cell(row=row_num, column=col_indices['author']).value
        
        # Skip empty rows
        if not book_title:
            continue
        
        try:
            unit_price = float(ws.cell(row=row_num, column=col_indices['unit_price']).value or 0)
            quantity = int(ws.cell(row=row_num, column=col_indices['quantity']).value or 0)
        except (ValueError, TypeError):
            continue
        
        total_price = unit_price * quantity
        
        books.append({
            'book_title': str(book_title),
            'author': str(author) if author else '',
            'unit_price': unit_price,
            'quantity': quantity,
            'total_price': total_price
        })
    
    return books


def create_formatted_bill(books, discount_percentage, original_filename):
    """
    Create formatted Excel bill with 3 copies side-by-side
    Returns: path to generated file
    """
    # Calculate totals
    subtotal = sum(book['total_price'] for book in books)
    discount_amount = subtotal * (discount_percentage / 100)
    final_total = subtotal - discount_amount
    
    # Generate bill number
    today = datetime.now()
    bill_number = f"BILL-{today.strftime('%Y%m%d')}-001"
    
    # Create workbook and worksheet
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Bill Copies"
    
    # Define styles
    header_font = Font(bold=True, size=14, color="FFFFFF")
    title_font = Font(bold=True, size=16)
    label_font = Font(bold=True)
    border_style = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    
    # Helper function to create a copy
    def create_bill_copy(start_col, label):
        """Create one copy of the bill starting at the specified column"""
        col = start_col
        
        # Title
        ws.merge_cells(f'{get_column_letter(col)}1:{get_column_letter(col+5)}1')
        title_cell = ws[f'{get_column_letter(col)}1']
        title_cell.value = "Book Purchase Bill"
        title_cell.font = title_font
        title_cell.alignment = Alignment(horizontal='center', vertical='center')
        
        # Date and Bill Number
        ws[f'{get_column_letter(col)}2'] = "Date:"
        ws[f'{get_column_letter(col+1)}2'] = today.strftime('%Y-%m-%d')
        ws[f'{get_column_letter(col)}3'] = "Bill No:"
        ws[f'{get_column_letter(col+1)}3'] = bill_number
        
        # Copy Label
        ws.merge_cells(f'{get_column_letter(col)}4:{get_column_letter(col+5)}4')
        label_cell = ws[f'{get_column_letter(col)}4']
        label_cell.value = label
        label_cell.font = Font(bold=True, size=12)
        label_cell.alignment = Alignment(horizontal='center')
        label_cell.fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
        
        # Table headers (row 5)
        headers = ['Book Title', 'Author', 'Unit Price', 'Quantity', 'Total Price']
        for i, header in enumerate(headers):
            cell = ws[f'{get_column_letter(col+i)}5']
            cell.value = header
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = border_style
        
        # Data rows
        row = 6
        for book in books:
            ws[f'{get_column_letter(col)}{row}'].value = book['book_title']
            ws[f'{get_column_letter(col+1)}{row}'].value = book['author']
            ws[f'{get_column_letter(col+2)}{row}'].value = f"{book['unit_price']:.2f}"
            ws[f'{get_column_letter(col+3)}{row}'].value = book['quantity']
            ws[f'{get_column_letter(col+4)}{row}'].value = f"{book['total_price']:.2f}"
            
            # Apply borders to all cells
            for c in range(col, col + 5):
                cell = ws[f'{get_column_letter(c)}{row}']
                cell.border = border_style
                cell.alignment = Alignment(horizontal='center' if c >= col+2 else 'left', vertical='center')
            
            row += 1
        
        # Footer section
        footer_row = row + 1
        
        # Subtotal
        ws[f'{get_column_letter(col+3)}{footer_row}'] = "Subtotal:"
        ws[f'{get_column_letter(col+3)}{footer_row}'].font = label_font
        subtotal_cell = ws[f'{get_column_letter(col+4)}{footer_row}']
        subtotal_cell.value = f"{subtotal:.2f}"
        subtotal_cell.font = label_font
        subtotal_cell.border = border_style
        
        # Discount %
        footer_row += 1
        ws[f'{get_column_letter(col+3)}{footer_row}'] = "Discount %:"
        ws[f'{get_column_letter(col+3)}{footer_row}'].font = label_font
        discount_pct_cell = ws[f'{get_column_letter(col+4)}{footer_row}']
        discount_pct_cell.value = f"{discount_percentage}%"
        discount_pct_cell.font = label_font
        discount_pct_cell.border = border_style
        
        # Discount Amount
        footer_row += 1
        ws[f'{get_column_letter(col+3)}{footer_row}'] = "Discount Amount:"
        ws[f'{get_column_letter(col+3)}{footer_row}'].font = label_font
        discount_amt_cell = ws[f'{get_column_letter(col+4)}{footer_row}']
        discount_amt_cell.value = f"{discount_amount:.2f}"
        discount_amt_cell.font = label_font
        discount_amt_cell.border = border_style
        
        # Final Total
        footer_row += 1
        ws[f'{get_column_letter(col+3)}{footer_row}'] = "Final Total:"
        ws[f'{get_column_letter(col+3)}{footer_row}'].font = Font(bold=True, size=12)
        total_cell = ws[f'{get_column_letter(col+4)}{footer_row}']
        total_cell.value = f"{final_total:.2f}"
        total_cell.font = Font(bold=True, size=12)
        total_cell.fill = PatternFill(start_color="FFC000", end_color="FFC000", fill_type="solid")
        total_cell.border = border_style
        
        # Set column widths
        ws.column_dimensions[get_column_letter(col)].width = 20
        ws.column_dimensions[get_column_letter(col+1)].width = 20
        ws.column_dimensions[get_column_letter(col+2)].width = 12
        ws.column_dimensions[get_column_letter(col+3)].width = 10
        ws.column_dimensions[get_column_letter(col+4)].width = 12
    
    # Create three copies
    create_bill_copy(1, "Retailer Copy")   # Columns A-F
    create_bill_copy(9, "Customer Copy")  # Columns I-N
    create_bill_copy(17, "Account Team Copy")  # Columns Q-V
    
    # Add vertical separator/visual distinction between copies (column G and O)
    # Set column width for spacing
    ws.column_dimensions['G'].width = 2
    ws.column_dimensions['O'].width = 2
    ws.column_dimensions['H'].width = 2
    ws.column_dimensions['P'].width = 2
    
    # Save file
    output_filename = f"{os.path.splitext(original_filename)[0]}_Bill_With_Discount.xlsx"
    output_path = os.path.join(app.config['GENERATED_BILLS_FOLDER'], output_filename)
    wb.save(output_path)
    
    return output_path, output_filename


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200


@app.route('/upload', methods=['POST'])
def upload_file():
    """
    Handle file upload and bill generation
    Expects: multipart/form-data with 'file' and 'discount' fields
    """
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Check file extension
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Only .xlsx files are allowed'}), 400
        
        # Get discount percentage
        discount_percentage = request.form.get('discount', '10')
        try:
            discount_percentage = float(discount_percentage)
            if discount_percentage < 0 or discount_percentage > 100:
                return jsonify({'error': 'Discount percentage must be between 0 and 100'}), 400
        except ValueError:
            return jsonify({'error': 'Invalid discount percentage'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Process Excel file
        books = process_excel_data(file_path)
        
        if len(books) == 0:
            return jsonify({'error': 'No valid book data found in the file'}), 400
        
        # Generate bill
        output_path, output_filename = create_formatted_bill(
            books, discount_percentage, filename
        )
        
        # Clean up uploaded file
        os.remove(file_path)
        
        return jsonify({
            'success': True,
            'message': 'Bill generated successfully',
            'filename': output_filename,
            'download_url': f'/download/{output_filename}'
        }), 200
        
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500


@app.route('/download/<filename>', methods=['GET'])
def download_file(filename):
    """Serve the generated bill file for download"""
    try:
        file_path = os.path.join(app.config['GENERATED_BILLS_FOLDER'], secure_filename(filename))
        if not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
        return send_file(file_path, as_attachment=True, download_name=filename)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)

