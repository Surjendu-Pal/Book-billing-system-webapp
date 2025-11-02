import React, { useState } from 'react';
import axios from 'axios';
import 'bootstrap/dist/css/bootstrap.min.css';
import './App.css';

function App() {
  const [file, setFile] = useState(null);
  const [discount, setDiscount] = useState(10);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState({ type: '', text: '' });
  const [downloadUrl, setDownloadUrl] = useState('');

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      // Validate file type
      if (!selectedFile.name.endsWith('.xlsx')) {
        setMessage({ type: 'danger', text: 'Please select a .xlsx file only' });
        setFile(null);
        return;
      }
      setFile(selectedFile);
      setMessage({ type: '', text: '' });
    }
  };

  const handleDiscountChange = (e) => {
    const value = parseFloat(e.target.value);
    if (!isNaN(value) && value >= 0 && value <= 100) {
      setDiscount(value);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!file) {
      setMessage({ type: 'warning', text: 'Please select an Excel file to upload' });
      return;
    }

    setLoading(true);
    setMessage({ type: '', text: '' });
    setDownloadUrl('');

    const formData = new FormData();
    formData.append('file', file);
    formData.append('discount', discount.toString());

    // Use environment variable for API URL, fallback to local development
    const API_URL = process.env.REACT_APP_API_URL || '';
    const uploadUrl = API_URL ? `${API_URL}/upload` : '/upload';

    try {
      const response = await axios.post(uploadUrl, formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      if (response.data.success) {
        setMessage({ 
          type: 'success', 
          text: response.data.message || 'Bill generated successfully!' 
        });
        // Construct download URL
        const downloadUrlPath = API_URL 
          ? `${API_URL}/download/${response.data.filename}`
          : `/download/${response.data.filename}`;
        setDownloadUrl(downloadUrlPath);
      }
    } catch (error) {
      const errorMessage = error.response?.data?.error || 'An error occurred while generating the bill';
      setMessage({ type: 'danger', text: errorMessage });
    } finally {
      setLoading(false);
    }
  };

  const handleDownload = () => {
    if (downloadUrl) {
      window.open(downloadUrl, '_blank');
    }
  };

  return (
    <div className="App">
      <div className="container mt-5">
        <div className="row justify-content-center">
          <div className="col-md-8 col-lg-6">
            <div className="card shadow-lg">
              <div className="card-header bg-primary text-white text-center">
                <h2 className="mb-0">📚 Book Bill Generator</h2>
              </div>
              <div className="card-body p-4">
                <form onSubmit={handleSubmit}>
                  {/* File Upload */}
                  <div className="mb-4">
                    <label htmlFor="fileInput" className="form-label fw-bold">
                      Upload Excel File (.xlsx)
                    </label>
                    <input
                      type="file"
                      className="form-control"
                      id="fileInput"
                      accept=".xlsx"
                      onChange={handleFileChange}
                      disabled={loading}
                      required
                    />
                    <small className="form-text text-muted">
                      File must contain columns: Book Title, Author, Unit Price, Quantity
                    </small>
                    {file && (
                      <div className="mt-2">
                        <span className="badge bg-info">Selected: {file.name}</span>
                      </div>
                    )}
                  </div>

                  {/* Discount Input */}
                  <div className="mb-4">
                    <label htmlFor="discountInput" className="form-label fw-bold">
                      Discount Percentage (%)
                    </label>
                    <input
                      type="number"
                      className="form-control"
                      id="discountInput"
                      min="0"
                      max="100"
                      step="0.1"
                      value={discount}
                      onChange={handleDiscountChange}
                      disabled={loading}
                      required
                    />
                    <small className="form-text text-muted">
                      Enter a value between 0 and 100
                    </small>
                  </div>

                  {/* Submit Button */}
                  <div className="d-grid mb-3">
                    <button
                      type="submit"
                      className="btn btn-primary btn-lg"
                      disabled={loading || !file}
                    >
                      {loading ? (
                        <>
                          <span className="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>
                          Generating Bill...
                        </>
                      ) : (
                        'Generate Bill'
                      )}
                    </button>
                  </div>
                </form>

                {/* Message Alert */}
                {message.text && (
                  <div className={`alert alert-${message.type} alert-dismissible fade show`} role="alert">
                    {message.text}
                    <button
                      type="button"
                      className="btn-close"
                      onClick={() => setMessage({ type: '', text: '' })}
                      aria-label="Close"
                    ></button>
                  </div>
                )}

                {/* Download Link */}
                {downloadUrl && (
                  <div className="mt-3">
                    <div className="alert alert-success">
                      <h5 className="alert-heading">✅ Bill Generated Successfully!</h5>
                      <p className="mb-3">Your bill is ready for download.</p>
                      <button
                        className="btn btn-success"
                        onClick={handleDownload}
                      >
                        📥 Download Bill
                      </button>
                    </div>
                  </div>
                )}

                {/* Info Section */}
                <div className="mt-4 p-3 bg-light rounded">
                  <h6 className="fw-bold mb-2">📋 Instructions:</h6>
                  <ul className="mb-0 small">
                    <li>Upload an Excel file (.xlsx) with columns: Book Title, Author, Unit Price, Quantity</li>
                    <li>Enter the discount percentage (default: 10%)</li>
                    <li>Click "Generate Bill" to create a formatted bill with 3 copies</li>
                    <li>Download the generated file with "_Bill_With_Discount.xlsx" suffix</li>
                  </ul>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;

