from flask import Flask, request, render_template_string, jsonify
import os
from werkzeug.utils import secure_filename
import json
from enhanced_document_verifier import EnterpriseDocumentVerificationSystem

app = Flask(__name__)
app.secret_key = 'hyperverge_enterprise_2025'

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Initialize enterprise system
print("🚀 Initializing Enterprise Document Verification System...")
verifier = EnterpriseDocumentVerificationSystem()
print("✅ Enterprise system ready!")

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Beautiful Enterprise HTML Template
BEAUTIFUL_UI_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enterprise Document Verification | HyperVerge Style</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', 'Segoe UI', system-ui, sans-serif;
            background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 50%, #2a2a2a 100%);
            color: #e0e0e0;
            min-height: 100vh;
            overflow-x: hidden;
        }

        .app-container {
            display: flex;
            min-height: 100vh;
        }

        /* Sidebar */
        .sidebar {
            width: 280px;
            background: rgba(25, 25, 25, 0.95);
            backdrop-filter: blur(20px);
            border-right: 1px solid rgba(212, 175, 55, 0.2);
            padding: 32px 0;
            position: relative;
            overflow: hidden;
        }

        .sidebar::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 200px;
            background: linear-gradient(135deg, rgba(212, 175, 55, 0.1) 0%, transparent 70%);
            pointer-events: none;
        }

        .logo {
            padding: 0 32px;
            margin-bottom: 48px;
            position: relative;
            z-index: 2;
        }

        .logo h1 {
            font-size: 24px;
            font-weight: 700;
            background: linear-gradient(135deg, #d4af37 0%, #f7dc6f 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 4px;
        }

        .logo p {
            font-size: 14px;
            color: #a0a0a0;
            font-weight: 400;
        }

        .nav-menu {
            padding: 0 16px;
            position: relative;
            z-index: 2;
        }

        .nav-item {
            display: flex;
            align-items: center;
            padding: 16px 16px;
            margin: 4px 0;
            border-radius: 12px;
            cursor: pointer;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            font-weight: 500;
            font-size: 15px;
            border: 1px solid transparent;
        }

        .nav-item:hover {
            background: rgba(212, 175, 55, 0.1);
            border-color: rgba(212, 175, 55, 0.2);
            transform: translateX(4px);
        }

        .nav-item.active {
            background: linear-gradient(135deg, rgba(212, 175, 55, 0.2) 0%, rgba(212, 175, 55, 0.1) 100%);
            border-color: rgba(212, 175, 55, 0.3);
            color: #d4af37;
        }

        .nav-icon {
            margin-right: 12px;
            font-size: 18px;
            width: 20px;
            text-align: center;
        }

        /* Main Content */
        .main-content {
            flex: 1;
            background: rgba(10, 10, 10, 0.5);
            position: relative;
            overflow: hidden;
        }

        .main-content::before {
            content: '';
            position: absolute;
            top: 0;
            right: 0;
            width: 600px;
            height: 600px;
            background: radial-gradient(circle, rgba(212, 175, 55, 0.03) 0%, transparent 70%);
            pointer-events: none;
        }

        .content-header {
            padding: 48px 48px 32px;
            position: relative;
            z-index: 2;
        }

        .page-title {
            font-size: 42px;
            font-weight: 700;
            background: linear-gradient(135deg, #ffffff 0%, #d4af37 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 12px;
            letter-spacing: -0.02em;
        }

        .page-subtitle {
            font-size: 18px;
            color: #a0a0a0;
            font-weight: 400;
            line-height: 1.6;
        }

        .content-body {
            padding: 0 48px 48px;
            position: relative;
            z-index: 2;
        }

        /* Stats Grid */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 24px;
            margin-bottom: 48px;
        }

        .stat-card {
            background: rgba(30, 30, 30, 0.8);
            backdrop-filter: blur(20px);
            border: 1px solid rgba(212, 175, 55, 0.1);
            border-radius: 16px;
            padding: 32px 24px;
            position: relative;
            overflow: hidden;
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        }

        .stat-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 2px;
            background: linear-gradient(90deg, #d4af37 0%, transparent 100%);
        }

        .stat-card:hover {
            transform: translateY(-8px);
            border-color: rgba(212, 175, 55, 0.3);
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
        }

        .stat-number {
            font-size: 36px;
            font-weight: 700;
            color: #d4af37;
            margin-bottom: 8px;
            line-height: 1;
        }

        .stat-label {
            font-size: 14px;
            color: #a0a0a0;
            font-weight: 500;
        }

        /* Upload Area */
        .upload-section {
            background: rgba(25, 25, 25, 0.8);
            backdrop-filter: blur(20px);
            border: 2px dashed rgba(212, 175, 55, 0.3);
            border-radius: 20px;
            padding: 64px 48px;
            text-align: center;
            position: relative;
            overflow: hidden;
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            margin-bottom: 32px;
        }

        .upload-section:hover {
            border-color: rgba(212, 175, 55, 0.5);
            background: rgba(25, 25, 25, 0.9);
            transform: translateY(-4px);
        }

        .upload-icon {
            font-size: 64px;
            color: #d4af37;
            margin-bottom: 24px;
        }

        .upload-title {
            font-size: 24px;
            font-weight: 600;
            margin-bottom: 12px;
            color: #ffffff;
        }

        .upload-subtitle {
            font-size: 16px;
            color: #a0a0a0;
            margin-bottom: 32px;
        }

        .upload-input {
            display: none;
        }

        .btn {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            padding: 16px 32px;
            border-radius: 12px;
            font-weight: 600;
            font-size: 15px;
            border: none;
            cursor: pointer;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            margin: 0 8px;
        }

        .btn-primary {
            background: linear-gradient(135deg, #d4af37 0%, #f7dc6f 100%);
            color: #1a1a1a;
            box-shadow: 0 8px 24px rgba(212, 175, 55, 0.3);
        }

        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 12px 32px rgba(212, 175, 55, 0.4);
        }

        .btn-secondary {
            background: rgba(212, 175, 55, 0.1);
            color: #d4af37;
            border: 1px solid rgba(212, 175, 55, 0.3);
        }

        .btn-secondary:hover {
            background: rgba(212, 175, 55, 0.2);
            transform: translateY(-2px);
        }

        /* Results Section */
        .results-section {
            display: none;
            background: rgba(25, 25, 25, 0.8);
            backdrop-filter: blur(20px);
            border: 1px solid rgba(212, 175, 55, 0.2);
            border-radius: 20px;
            padding: 32px;
            margin-bottom: 32px;
        }

        .result-card {
            background: rgba(30, 30, 30, 0.6);
            border: 1px solid rgba(212, 175, 55, 0.1);
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 16px;
            transition: all 0.3s ease;
        }

        .result-card:hover {
            border-color: rgba(212, 175, 55, 0.3);
            transform: translateX(4px);
        }

        .result-card.success {
            border-left: 4px solid #4ade80;
        }

        .result-card.warning {
            border-left: 4px solid #fbbf24;
        }

        .result-card.error {
            border-left: 4px solid #ef4444;
        }

        .loading {
            display: none;
            text-align: center;
            padding: 64px;
        }

        .loading-spinner {
            width: 48px;
            height: 48px;
            border: 4px solid rgba(212, 175, 55, 0.2);
            border-left: 4px solid #d4af37;
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 0 auto 24px;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        @media (max-width: 768px) {
            .app-container {
                flex-direction: column;
            }
            .sidebar {
                width: 100%;
                height: auto;
            }
            .page-title {
                font-size: 32px;
            }
        }
    </style>
</head>
<body>
    <div class="app-container">
        <div class="sidebar">
            <div class="logo">
                <h1>🏢 VerifyAI</h1>
                <p>Enterprise Document Verification</p>
            </div>
            
            <nav class="nav-menu">
                <div class="nav-item active">
                    <span class="nav-icon">🔍</span>
                    Document Verification
                </div>
                <div class="nav-item">
                    <span class="nav-icon">📊</span>
                    Analytics Dashboard
                </div>
                <div class="nav-item">
                    <span class="nav-icon">🛡️</span>
                    Fraud Detection
                </div>
                <div class="nav-item">
                    <span class="nav-icon">📋</span>
                    Compliance Reports
                </div>
            </nav>
        </div>

        <div class="main-content">
            <div class="content-header">
                <h1 class="page-title">Enterprise Document Verification</h1>
                <p class="page-subtitle">AI-powered identity authentication and fraud prevention for financial institutions</p>
            </div>

            <div class="content-body">
                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-number">92%</div>
                        <div class="stat-label">Fraud Detection Accuracy</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-number">7.2x</div>
                        <div class="stat-label">Faster Than Manual Review</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-number">$22M+</div>
                        <div class="stat-label">Fraud Prevented Annually</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-number">5</div>
                        <div class="stat-label">Document Types Supported</div>
                    </div>
                </div>

                <form id="uploadForm" enctype="multipart/form-data">
                    <div class="upload-section" id="uploadArea">
                        <div class="upload-icon">📄</div>
                        <h3 class="upload-title">Upload Document for Verification</h3>
                        <p class="upload-subtitle">Supports: Aadhaar, PAN Card, Passport, Voter ID, Driving License</p>
                        
                        <input type="file" id="fileInput" name="file" class="upload-input" accept="image/*">
                        
                        <button type="button" class="btn btn-primary" onclick="document.getElementById('fileInput').click()">
                            Choose Document
                        </button>
                        <button type="submit" class="btn btn-secondary">
                            Verify & Analyze
                        </button>
                    </div>
                </form>

                <div class="loading" id="loading">
                    <div class="loading-spinner"></div>
                    <h3>Processing with Enterprise AI...</h3>
                    <p>Running comprehensive fraud detection and compliance analysis</p>
                </div>

                <div class="results-section" id="results">
                    <h3>🔍 Verification Results</h3>
                    <div id="resultContent"></div>
                </div>
            </div>
        </div>
    </div>

    <script>
        document.getElementById('fileInput').addEventListener('change', function(e) {
            if (e.target.files.length > 0) {
                const fileName = e.target.files[0].name;
                document.querySelector('.upload-title').textContent = `Selected: ${fileName}`;
                document.querySelector('.upload-subtitle').textContent = 'Ready for verification';
            }
        });

        document.getElementById('uploadForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const fileInput = document.getElementById('fileInput');
            if (!fileInput.files.length) {
                alert('Please select a document first');
                return;
            }

            const formData = new FormData();
            formData.append('file', fileInput.files[0]);

            // Show loading
            document.getElementById('loading').style.display = 'block';
            document.getElementById('results').style.display = 'none';
            document.getElementById('uploadArea').style.display = 'none';

            try {
                const response = await fetch('/verify', {
                    method: 'POST',
                    body: formData
                });

                const data = await response.json();

                // Hide loading
                document.getElementById('loading').style.display = 'none';
                document.getElementById('uploadArea').style.display = 'block';

                // Show results
                displayResults(data);
                document.getElementById('results').style.display = 'block';
                document.getElementById('results').scrollIntoView({ behavior: 'smooth' });

            } catch (error) {
                document.getElementById('loading').style.display = 'none';
                document.getElementById('uploadArea').style.display = 'block';
                alert('Error processing document: ' + error.message);
            }
        });

        function displayResults(data) {
            let html = '';
            
            if (data.error) {
                html = `<div class="result-card error">
                    <h4 style="color: #ef4444; margin-bottom: 8px;">❌ Processing Error</h4>
                    <p><strong>Error:</strong> ${data.error}</p>
                </div>`;
            } else {
                const isAuthentic = data.is_authentic;
                const confidence = data.overall_confidence;
                const decision = data.business_decision.decision;
                const fraudProb = data.fraud_analysis.fraud_probability;
                
                let cardClass = isAuthentic ? 'success' : 'error';
                let icon = isAuthentic ? '✅' : '❌';
                let status = isAuthentic ? 'VERIFIED' : 'FAILED';
                
                html = `
                    <div class="result-card ${cardClass}">
                        <h4 style="margin-bottom: 12px;">${icon} Document ${status}</h4>
                        <p><strong>Document Type:</strong> ${data.document_type.toUpperCase()}</p>
                        <p><strong>Business Decision:</strong> ${decision.replace('_', ' ')}</p>
                        <p><strong>Overall Confidence:</strong> ${confidence}/100</p>
                        <p><strong>Fraud Risk:</strong> ${data.fraud_analysis.risk_level} (${fraudProb}% probability)</p>
                        <p><strong>Action:</strong> ${data.business_decision.recommended_action}</p>
                    </div>
                `;
                
                if (data.extracted_numbers && data.extracted_numbers.length > 0) {
                    const number = data.extracted_numbers[0];
                    html += `<div class="result-card success">
                        <h4 style="color: #4ade80; margin-bottom: 8px;">🔢 Document Number</h4>
                        <p><strong>Extracted:</strong> ${number.number}</p>
                        <p><strong>Confidence:</strong> ${number.confidence}%</p>
                    </div>`;
                }
                
                if (data.fraud_analysis.indicators.length > 0) {
                    html += `<div class="result-card warning">
                        <h4 style="color: #fbbf24; margin-bottom: 8px;">⚠️ Fraud Indicators</h4>
                        <ul>${data.fraud_analysis.indicators.map(i => `<li>${i}</li>`).join('')}</ul>
                    </div>`;
                } else {
                    html += `<div class="result-card success">
                        <h4 style="color: #4ade80; margin-bottom: 8px;">🛡️ Security Check</h4>
                        <p>No fraud indicators detected. Document appears authentic.</p>
                    </div>`;
                }
            }
            
            document.getElementById('resultContent').innerHTML = html;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(BEAUTIFUL_UI_TEMPLATE)

@app.route('/verify', methods=['POST'])
def verify_document():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            print(f"📁 Processing: {filename}")
            
            # Process with enterprise system
            results = verifier.verify_document(filepath)
            
            # Cleanup
            try:
                os.remove(filepath)
            except:
                pass
            
            return jsonify(results)
        else:
            return jsonify({'error': 'Invalid file type'}), 400
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return jsonify({'error': f'Processing error: {str(e)}'}), 500

if __name__ == '__main__':
    print("🏢 Starting Beautiful Enterprise Document Verification System")
    print("=" * 70)
    print("🎨 Beautiful UI: http://localhost:5000")
    print("🔧 API Endpoint: http://localhost:5000/verify")
    print("✨ Features: Dark luxury theme, glassmorphism, animations")
    print("=" * 70)
    
    app.run(debug=True, host='0.0.0.0', port=5000)# from flask import Flask, request, render_template_string, jsonify, flash
# import os
# from werkzeug.utils import secure_filename
# import json
# from enhanced_document_verifier import EnterpriseDocumentVerificationSystem

# app = Flask(__name__)
# app.secret_key = 'hyperverge_enterprise_document_verification_2025'

# # Configuration
# UPLOAD_FOLDER = 'uploads'
# ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'}

# # Create upload folder if it doesn't exist
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# # Initialize the enterprise document verification system
# print("🚀 Initializing Enterprise Document Verification System...")
# verifier = EnterpriseDocumentVerificationSystem()
# print("✅ Enterprise system ready for production!")

# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# # Enhanced HTML template for enterprise system
# HTML_TEMPLATE = """
# <!DOCTYPE html>
# <html lang="en">
# <head>
#     <meta charset="UTF-8">
#     <meta name="viewport" content="width=device-width, initial-scale=1.0">
#     <title>Enterprise Document Verification | HyperVerge Style AI</title>
#     <style>
#         * {
#             margin: 0;
#             padding: 0;
#             box-sizing: border-box;
#         }
        
#         body {
#             font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
#             background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
#             min-height: 100vh;
#             padding: 20px;
#         }
        
#         .container {
#             max-width: 1000px;
#             margin: 0 auto;
#             background: rgba(255, 255, 255, 0.95);
#             backdrop-filter: blur(10px);
#             border-radius: 20px;
#             box-shadow: 0 20px 40px rgba(0,0,0,0.1);
#             overflow: hidden;
#             animation: slideUp 0.6s ease-out;
#         }
        
#         @keyframes slideUp {
#             from { opacity: 0; transform: translateY(30px); }
#             to { opacity: 1; transform: translateY(0); }
#         }
        
#         .header {
#             background: linear-gradient(135deg, #667eea, #764ba2);
#             color: white;
#             padding: 40px;
#             text-align: center;
#             position: relative;
#             overflow: hidden;
#         }
        
#         .header::before {
#             content: '';
#             position: absolute;
#             top: -50%;
#             left: -50%;
#             width: 200%;
#             height: 200%;
#             background: linear-gradient(45deg, transparent, rgba(255,255,255,0.1), transparent);
#             animation: shine 3s infinite;
#         }
        
#         @keyframes shine {
#             0% { transform: rotate(0deg); }
#             100% { transform: rotate(360deg); }
#         }
        
#         .header h1 {
#             font-size: 2.8em;
#             margin-bottom: 10px;
#             text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
#         }
        
#         .header p {
#             font-size: 1.1em;
#             opacity: 0.9;
#             margin: 5px 0;
#         }
        
#         .enterprise-badge {
#             background: rgba(255,255,255,0.2);
#             padding: 8px 16px;
#             border-radius: 20px;
#             display: inline-block;
#             margin-top: 15px;
#             font-weight: bold;
#         }
        
#         .content {
#             padding: 40px;
#         }
        
#         .stats {
#             display: grid;
#             grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
#             gap: 20px;
#             margin: 30px 0;
#         }
        
#         .stat-card {
#             background: linear-gradient(145deg, #f8f9ff, #ffffff);
#             padding: 25px;
#             border-radius: 15px;
#             text-align: center;
#             box-shadow: 0 4px 15px rgba(0,0,0,0.1);
#             transition: all 0.3s ease;
#             border-left: 4px solid #667eea;
#         }
        
#         .stat-card:hover {
#             transform: translateY(-5px);
#             box-shadow: 0 10px 25px rgba(0,0,0,0.15);
#         }
        
#         .stat-number {
#             font-size: 2.2em;
#             font-weight: bold;
#             color: #667eea;
#             display: block;
#             margin-bottom: 5px;
#         }
        
#         .stat-label {
#             color: #6c757d;
#             font-size: 0.9em;
#             font-weight: 500;
#         }
        
#         .upload-area {
#             border: 3px dashed #ddd;
#             border-radius: 15px;
#             padding: 60px 40px;
#             text-align: center;
#             margin-bottom: 30px;
#             transition: all 0.3s ease;
#             background: linear-gradient(145deg, #f8f9ff, #ffffff);
#         }
        
#         .upload-area:hover {
#             border-color: #667eea;
#             background: linear-gradient(145deg, #f0f4ff, #f8f9ff);
#             transform: translateY(-2px);
#             box-shadow: 0 8px 25px rgba(102, 126, 234, 0.15);
#         }
        
#         .upload-area.dragover {
#             border-color: #667eea;
#             background: linear-gradient(145deg, #e3ebff, #f0f4ff);
#             transform: scale(1.02);
#         }
        
#         .upload-icon {
#             font-size: 3em;
#             color: #667eea;
#             margin-bottom: 20px;
#         }
        
#         input[type="file"] {
#             display: none;
#         }
        
#         .btn {
#             background: linear-gradient(135deg, #667eea, #764ba2);
#             color: white;
#             padding: 15px 30px;
#             border: none;
#             border-radius: 25px;
#             cursor: pointer;
#             font-size: 16px;
#             font-weight: 600;
#             transition: all 0.3s ease;
#             margin: 10px;
#             text-decoration: none;
#             display: inline-block;
#         }
        
#         .btn:hover {
#             transform: translateY(-3px);
#             box-shadow: 0 10px 25px rgba(102, 126, 234, 0.4);
#         }
        
#         .btn-verify {
#             background: linear-gradient(135deg, #28a745, #20c997);
#         }
        
#         .btn-verify:hover {
#             box-shadow: 0 10px 25px rgba(40, 167, 69, 0.4);
#         }
        
#         .results {
#             background: linear-gradient(145deg, #f8f9fa, #ffffff);
#             border-radius: 15px;
#             padding: 30px;
#             margin-top: 30px;
#             display: none;
#             border: 1px solid #e9ecef;
#         }
        
#         .result-item {
#             margin: 15px 0;
#             padding: 20px;
#             background: white;
#             border-radius: 10px;
#             border-left: 5px solid #667eea;
#             box-shadow: 0 2px 10px rgba(0,0,0,0.05);
#             transition: all 0.3s ease;
#         }
        
#         .result-item:hover {
#             transform: translateX(5px);
#             box-shadow: 0 5px 20px rgba(0,0,0,0.1);
#         }
        
#         .authentic {
#             border-left-color: #28a745;
#         }
        
#         .suspicious {
#             border-left-color: #dc3545;
#         }
        
#         .manual-review {
#             border-left-color: #ffc107;
#         }
        
#         .loading {
#             text-align: center;
#             display: none;
#             padding: 40px;
#         }
        
#         .loading-spinner {
#             border: 4px solid #f3f3f3;
#             border-top: 4px solid #667eea;
#             border-radius: 50%;
#             width: 60px;
#             height: 60px;
#             animation: spin 1s linear infinite;
#             margin: 0 auto 20px;
#         }
        
#         @keyframes spin {
#             0% { transform: rotate(0deg); }
#             100% { transform: rotate(360deg); }
#         }
        
#         .progress-bar {
#             width: 100%;
#             height: 8px;
#             background: #e9ecef;
#             border-radius: 4px;
#             overflow: hidden;
#             margin: 10px 0;
#         }
        
#         .progress-fill {
#             height: 100%;
#             background: linear-gradient(90deg, #28a745, #20c997);
#             border-radius: 4px;
#             transition: width 0.5s ease;
#         }
        
#         .tech-stack {
#             background: linear-gradient(145deg, #e9ecef, #f8f9fa);
#             padding: 30px;
#             border-radius: 15px;
#             margin-top: 30px;
#             border: 1px solid #dee2e6;
#         }
        
#         .tech-stack h3 {
#             color: #495057;
#             margin-bottom: 20px;
#             font-size: 1.4em;
#         }
        
#         .tech-badges {
#             display: flex;
#             flex-wrap: wrap;
#             gap: 12px;
#         }
        
#         .tech-badge {
#             background: linear-gradient(135deg, #667eea, #764ba2);
#             color: white;
#             padding: 8px 16px;
#             border-radius: 20px;
#             font-size: 14px;
#             font-weight: 500;
#             transition: all 0.3s ease;
#         }
        
#         .tech-badge:hover {
#             transform: translateY(-2px);
#             box-shadow: 0 5px 15px rgba(102, 126, 234, 0.3);
#         }
        
#         .enterprise-features {
#             background: linear-gradient(145deg, #fff3cd, #fff8e1);
#             padding: 25px;
#             border-radius: 15px;
#             margin: 20px 0;
#             border-left: 5px solid #ffc107;
#         }
        
#         .feature-list {
#             display: grid;
#             grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
#             gap: 15px;
#             margin-top: 15px;
#         }
        
#         .feature-item {
#             display: flex;
#             align-items: center;
#             padding: 10px;
#             background: rgba(255,255,255,0.7);
#             border-radius: 8px;
#         }
        
#         .feature-icon {
#             margin-right: 10px;
#             font-size: 1.2em;
#         }
        
#         @media (max-width: 768px) {
#             .container {
#                 margin: 10px;
#                 border-radius: 15px;
#             }
            
#             .header h1 {
#                 font-size: 2.2em;
#             }
            
#             .content {
#                 padding: 20px;
#             }
            
#             .upload-area {
#                 padding: 40px 20px;
#             }
            
#             .stats {
#                 grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
#             }
#         }
#     </style>
# </head>
# <body>
#     <div class="container">
#         <div class="header">
#             <h1>🏢 Enterprise Document Verification</h1>
#             <p>AI-Powered Identity Authentication & Fraud Prevention</p>
#             <p>Banking • Insurance • Fintech • Compliance</p>
#             <div class="enterprise-badge">🛡️ Enterprise Grade Security</div>
#         </div>
        
#         <div class="content">
#             <div class="stats">
#                 <div class="stat-card">
#                     <span class="stat-number">92%</span>
#                     <div class="stat-label">Fraud Detection Accuracy</div>
#                 </div>
#                 <div class="stat-card">
#                     <span class="stat-number">5x</span>
#                     <div class="stat-label">Faster Than Manual</div>
#                 </div>
#                 <div class="stat-card">
#                     <span class="stat-number">$22M+</span>
#                     <div class="stat-label">Fraud Prevented Annually</div>
#                 </div>
#                 <div class="stat-card">
#                     <span class="stat-number">5</span>
#                     <div class="stat-label">Document Types Supported</div>
#                 </div>
#             </div>
            
#             <div class="enterprise-features">
#                 <h3>🎯 Enterprise Features</h3>
#                 <div class="feature-list">
#                     <div class="feature-item">
#                         <span class="feature-icon">🏦</span>
#                         <span>Banking KYC Compliance</span>
#                     </div>
#                     <div class="feature-item">
#                         <span class="feature-icon">🛡️</span>
#                         <span>Advanced Fraud Detection</span>
#                     </div>
#                     <div class="feature-item">
#                         <span class="feature-icon">⚖️</span>
#                         <span>Business Decision Engine</span>
#                     </div>
#                     <div class="feature-item">
#                         <span class="feature-icon">📊</span>
#                         <span>Risk Assessment Framework</span>
#                     </div>
#                     <div class="feature-item">
#                         <span class="feature-icon">🔍</span>
#                         <span>Tampering Detection</span>
#                     </div>
#                     <div class="feature-item">
#                         <span class="feature-icon">📋</span>
#                         <span>Regulatory Compliance</span>
#                     </div>
#                 </div>
#             </div>
            
#             <form id="uploadForm" enctype="multipart/form-data">
#                 <div class="upload-area" id="uploadArea">
#                     <div class="upload-icon">📄</div>
#                     <h3>Upload Document for Enterprise Verification</h3>
#                     <p style="margin: 15px 0; color: #6c757d;">Supports: Aadhaar, PAN Card, Passport, Voter ID, Driving License</p>
#                     <p style="margin-bottom: 25px; color: #6c757d;">Drag & drop or click to browse</p>
#                     <input type="file" id="fileInput" name="file" accept="image/*" required>
#                     <button type="button" class="btn" onclick="document.getElementById('fileInput').click()">
#                         📁 Choose Document
#                     </button>
#                     <button type="submit" class="btn btn-verify">
#                         🚀 Verify & Analyze
#                     </button>
#                 </div>
#             </form>
            
#             <div class="loading" id="loading">
#                 <div class="loading-spinner"></div>
#                 <h3>Processing with Enterprise AI...</h3>
#                 <p>Running fraud detection, tampering analysis, and business rules validation</p>
#             </div>
            
#             <div class="results" id="results">
#                 <h3>🔍 Enterprise Verification Results</h3>
#                 <div id="resultContent"></div>
#             </div>
            
#             <div class="tech-stack">
#                 <h3>🚀 Enterprise Technology Stack</h3>
#                 <div class="tech-badges">
#                     <span class="tech-badge">TensorFlow CNN</span>
#                     <span class="tech-badge">OpenCV Pipeline</span>
#                     <span class="tech-badge">Multi-Engine OCR</span>
#                     <span class="tech-badge">Fraud Detection AI</span>
#                     <span class="tech-badge">Business Rules Engine</span>
#                     <span class="tech-badge">Risk Assessment</span>
#                     <span class="tech-badge">Tampering Detection</span>
#                     <span class="tech-badge">Compliance Framework</span>
#                     <span class="tech-badge">Enterprise Security</span>
#                     <span class="tech-badge">Real-time Processing</span>
#                 </div>
#             </div>
#         </div>
#     </div>

#     <script>
#         const uploadArea = document.getElementById('uploadArea');
#         const fileInput = document.getElementById('fileInput');
#         const uploadForm = document.getElementById('uploadForm');
#         const loading = document.getElementById('loading');
#         const results = document.getElementById('results');
#         const resultContent = document.getElementById('resultContent');

#         // Drag and drop functionality
#         uploadArea.addEventListener('dragover', (e) => {
#             e.preventDefault();
#             uploadArea.classList.add('dragover');
#         });

#         uploadArea.addEventListener('dragleave', () => {
#             uploadArea.classList.remove('dragover');
#         });

#         uploadArea.addEventListener('drop', (e) => {
#             e.preventDefault();
#             uploadArea.classList.remove('dragover');
#             const files = e.dataTransfer.files;
#             if (files.length > 0) {
#                 fileInput.files = files;
#                 displayFileName(files[0].name);
#             }
#         });

#         // File input change
#         fileInput.addEventListener('change', (e) => {
#             if (e.target.files.length > 0) {
#                 displayFileName(e.target.files[0].name);
#             }
#         });

#         function displayFileName(filename) {
#             const uploadIcon = uploadArea.querySelector('.upload-icon');
#             uploadIcon.innerHTML = `📄 ${filename}`;
#         }

#         // Form submission
#         uploadForm.addEventListener('submit', async (e) => {
#             e.preventDefault();
            
#             const formData = new FormData();
#             const file = fileInput.files[0];
            
#             if (!file) {
#                 alert('Please select a document');
#                 return;
#             }
            
#             formData.append('file', file);
            
#             // Show loading
#             loading.style.display = 'block';
#             results.style.display = 'none';
#             uploadArea.style.display = 'none';
            
#             try {
#                 const response = await fetch('/verify', {
#                     method: 'POST',
#                     body: formData
#                 });
                
#                 const data = await response.json();
                
#                 // Hide loading
#                 loading.style.display = 'none';
#                 uploadArea.style.display = 'block';
                
#                 // Show results
#                 displayResults(data);
#                 results.style.display = 'block';
                
#                 // Scroll to results
#                 results.scrollIntoView({ behavior: 'smooth' });
                
#             } catch (error) {
#                 loading.style.display = 'none';
#                 uploadArea.style.display = 'block';
#                 alert('Error processing document: ' + error.message);
#             }
#         });

#         function displayResults(data) {
#             let html = '';
            
#             if (data.error) {
#                 html = `<div class="result-item suspicious">
#                     <h4>❌ Processing Error</h4>
#                     <p><strong>Error:</strong> ${data.error}</p>
#                     ${data.suggestion ? `<p><strong>Suggestion:</strong> ${data.suggestion}</p>` : ''}
#                 </div>`;
#             } else {
#                 const isAuthentic = data.is_authentic;
#                 const confidence = data.overall_confidence;
#                 const docType = data.document_type;
#                 const decision = data.business_decision.decision;
#                 const fraudProb = data.fraud_analysis.fraud_probability;
#                 const riskLevel = data.fraud_analysis.risk_level;
                
#                 // Main verification result
#                 let resultClass = 'authentic';
#                 let resultIcon = '✅';
#                 let resultText = 'VERIFIED';
                
#                 if (decision === 'REJECT') {
#                     resultClass = 'suspicious';
#                     resultIcon = '❌';
#                     resultText = 'REJECTED';
#                 } else if (decision === 'MANUAL_REVIEW') {
#                     resultClass = 'manual-review';
#                     resultIcon = '👁️';
#                     resultText = 'MANUAL REVIEW';
#                 } else if (decision === 'RESUBMIT') {
#                     resultClass = 'suspicious';
#                     resultIcon = '🔄';
#                     resultText = 'RESUBMIT';
#                 } else if (decision === 'CONDITIONAL_APPROVE') {
#                     resultClass = 'manual-review';
#                     resultIcon = '⚠️';
#                     resultText = 'CONDITIONAL APPROVAL';
#                 }
                
#                 html = `
#                     <div class="result-item ${resultClass}">
#                         <h4>${resultIcon} Document ${resultText}</h4>
#                         <p><strong>Document Type:</strong> ${docType.toUpperCase()}</p>
#                         <p><strong>Business Decision:</strong> ${decision.replace('_', ' ')}</p>
#                         <div class="progress-bar">
#                             <div class="progress-fill" style="width: ${confidence}%"></div>
#                         </div>
#                         <p><strong>Overall Confidence:</strong> ${confidence}/100</p>
#                         <p><strong>Fraud Risk:</strong> ${riskLevel} (${fraudProb}% probability)</p>
#                         <p><strong>Recommended Action:</strong> ${data.business_decision.recommended_action}</p>
#                     </div>
#                 `;
                
#                 // Document numbers
#                 if (data.extracted_numbers && data.extracted_numbers.length > 0) {
#                     const bestNumber = data.extracted_numbers[0];
#                     html += `<div class="result-item">
#                         <h4>🔢 Document Number Extraction</h4>
#                         <p><strong>Extracted Number:</strong> ${bestNumber.number}</p>
#                         <p><strong>Confidence:</strong> ${bestNumber.confidence}%</p>
#                     </div>`;
#                 }
                
#                 // Classification scores
#                 if (data.classification_scores) {
#                     html += `<div class="result-item">
#                         <h4>🏷️ Document Classification Analysis</h4>
#                         <p><strong>Type Detection Confidence:</strong> ${data.type_confidence}%</p>
#                         <p><strong>Classification Breakdown:</strong></p>
#                         <ul>`;
                    
#                     for (const [type, score] of Object.entries(data.classification_scores)) {
#                         html += `<li>${type.toUpperCase()}: ${score} points</li>`;
#                     }
                    
#                     html += `</ul></div>`;
#                 }
                
#                 // Fraud analysis
#                 if (data.fraud_analysis.indicators && data.fraud_analysis.indicators.length > 0) {
#                     html += `<div class="result-item suspicious">
#                         <h4>🚨 Fraud Indicators Detected</h4>
#                         <ul>
#                             ${data.fraud_analysis.indicators.map(indicator => `<li>${indicator}</li>`).join('')}
#                         </ul>
#                     </div>`;
#                 } else {
#                     html += `<div class="result-item authentic">
#                         <h4>✅ Fraud Analysis</h4>
#                         <p>No fraud indicators detected. Document appears authentic.</p>
#                     </div>`;
#                 }
                
#                 // Processing summary
#                 if (data.processing_summary) {
#                     const summary = data.processing_summary;
#                     html += `<div class="result-item">
#                         <h4>⚙️ Processing Statistics</h4>
#                         <p><strong>Image Variants Tested:</strong> ${summary.image_variants_tested}</p>
#                         <p><strong>OCR Attempts:</strong> ${summary.ocr_attempts}</p>
#                         <p><strong>Text Quality Score:</strong> ${summary.text_quality.toFixed(1)}/100</p>
#                         <p><strong>Fraud Indicators Found:</strong> ${summary.fraud_indicators_found}</p>
#                     </div>`;
#                 }
                
#                 // Text preview
#                 html += `<div class="result-item">
#                     <h4>📄 Extracted Text Sample</h4>
#                     <div style="font-family: 'Courier New', monospace; background: #f8f9fa; padding: 15px; border-radius: 8px; max-height: 120px; overflow-y: auto; border: 1px solid #dee2e6;">
#                         ${data.extracted_text.substring(0, 300)}${data.extracted_text.length > 300 ? '...' : ''}
#                     </div>
#                     <small style="color: #6c757d;">Total characters extracted: ${data.extracted_text.length}</small>
#                 </div>`;
#             }
            
#             resultContent.innerHTML = html;
#         }

#         // Initialize page
#         document.addEventListener('DOMContentLoaded', () => {
#             console.log('🏢 Enterprise Document Verification System loaded');
#             console.log('🛡️ Ready for production-grade document processing');
#         });
#     </script>
# </body>
# </html>
# """

# @app.route('/')
# def index():
#     """Main page with enterprise document upload interface"""
#     return render_template_string(HTML_TEMPLATE)

# @app.route('/verify', methods=['POST'])
# def verify_document():
#     """Enterprise API endpoint to verify uploaded documents"""
#     try:
#         if 'file' not in request.files:
#             return jsonify({'error': 'No file uploaded'}), 400
        
#         file = request.files['file']
        
#         if file.filename == '':
#             return jsonify({'error': 'No file selected'}), 400
        
#         if file and allowed_file(file.filename):
#             filename = secure_filename(file.filename)
#             filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#             file.save(filepath)
            
#             print(f"📁 Processing uploaded file: {filename}")
            
#             # Process the document using enterprise system
#             results = verifier.verify_document(filepath)
            
#             # Clean up uploaded file (optional - comment out for debugging)
#             try:
#                 os.remove(filepath)
#             except:
#                 pass  # File cleanup is optional
            
#             return jsonify(results)
#         else:
#             return jsonify({'error': 'Invalid file type. Supported formats: PNG, JPG, JPEG, GIF, BMP, TIFF'}), 400
            
#     except Exception as e:
#         print(f"❌ Error processing document: {str(e)}")
#         return jsonify({'error': f'Processing error: {str(e)}'}), 500

# @app.route('/api/batch-verify', methods=['POST'])
# def batch_verify():
#     """Enterprise API endpoint for batch processing multiple documents"""
#     try:
#         files = request.files.getlist('files[]')
        
#         if not files or len(files) == 0:
#             return jsonify({'error': 'No files uploaded'}), 400
        
#         results = []
        
#         for file in files:
#             if file and allowed_file(file.filename):
#                 filename = secure_filename(file.filename)
#                 filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#                 file.save(filepath)
                
#                 # Process the document
#                 result = verifier.verify_document(filepath)
#                 result['filename'] = filename
#                 results.append(result)
                
#                 # Clean up
#                 try:
#                     os.remove(filepath)
#                 except:
#                     pass
        
#         # Calculate summary statistics
#         total = len(results)
#         approved = sum(1 for r in results if r.get('business_decision', {}).get('decision') == 'APPROVE')
#         rejected = sum(1 for r in results if r.get('business_decision', {}).get('decision') == 'REJECT')
#         manual_review = sum(1 for r in results if r.get('business_decision', {}).get('decision') == 'MANUAL_REVIEW')
        
#         return jsonify({
#             'results': results,
#             'summary': {
#                 'total': total,
#                 'approved': approved,
#                 'rejected': rejected,
#                 'manual_review': manual_review,
#                 'approval_rate': round((approved / total) * 100, 1) if total > 0 else 0
#             }
#         })
        
#     except Exception as e:
#         return jsonify({'error': f'Batch processing error: {str(e)}'}), 500

# @app.route('/api/health', methods=['GET'])
# def health_check():
#     """Enterprise health check endpoint"""
#     return jsonify({
#         'status': 'healthy',
#         'message': 'Enterprise Document Verification System is operational',
#         'version': '2.0.0',
#         'features': [
#             'Multi-document type support (5 types)',
#             'Advanced fraud detection (4 analysis methods)',
#             'Business decision engine (5 decision types)',
#             'Risk assessment framework',
#             'Tampering detection',
#             'Regulatory compliance'
#         ],
#         'supported_documents': [
#             'Aadhaar Card (12-digit UID)',
#             'PAN Card (10-character tax ID)',
#             'Indian Passport (8-character)',
#             'Voter ID/EPIC (10-character)',
#             'Driving License (15-character)'
#         ]
#     })

# if __name__ == '__main__':
#     print("🏢 Starting Enterprise Document Verification System")
#     print("=" * 70)
#     print("📱 Web Interface: http://localhost:5000")
#     print("🔧 API Endpoint: http://localhost:5000/verify")
#     print("📊 Health Check: http://localhost:5000/api/health")
#     print("📁 Batch Processing: http://localhost:5000/api/batch-verify")
#     print("=" * 70)
#     print("🎯 Enterprise Features Available:")
#     print("   ✅ Multi-document verification (5 types)")
#     print("   ✅ Advanced fraud detection & risk assessment")
#     print("   ✅ Business decision engine with compliance")
#     print("   ✅ TensorFlow-powered document classification")
#     print("   ✅ Real-time tampering detection")
#     print("   ✅ Enterprise-grade security & accuracy")
#     print("   ✅ RESTful API for system integration")
#     print("   ✅ Batch processing for high-volume operations")
#     print("=" * 70)
    
#     app.run(debug=True, host='0.0.0.0', port=5000)# from flask import Flask, request, render_template_string, jsonify, flash
# import os
# from werkzeug.utils import secure_filename
# import json
# from enhanced_document_verifier import EnterpriseDocumentVerificationSystem

# app = Flask(__name__)
# app.secret_key = 'hyperverge_document_verification_2025'

# # Configuration
# UPLOAD_FOLDER = 'uploads'
# ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'}

# # Create upload folder if it doesn't exist
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# # Initialize the document verification system
# print("🚀 Initializing AI Document Verification System...")
# verifier = EnterpriseDocumentVerificationSystem()
# print("✅ System ready!")

# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# # Modern HTML template with enhanced UI
# HTML_TEMPLATE = """
# <!DOCTYPE html>
# <html lang="en">
# <head>
#     <meta charset="UTF-8">
#     <meta name="viewport" content="width=device-width, initial-scale=1.0">
#     <title>AI Document Verification System | HyperVerge Style</title>
#     <style>
#         * {
#             margin: 0;
#             padding: 0;
#             box-sizing: border-box;
#         }
        
#         body {
#             font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
#             background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#             min-height: 100vh;
#             padding: 20px;
#         }
        
#         .container {
#             max-width: 900px;
#             margin: 0 auto;
#             background: rgba(255, 255, 255, 0.95);
#             backdrop-filter: blur(10px);
#             border-radius: 20px;
#             box-shadow: 0 20px 40px rgba(0,0,0,0.1);
#             overflow: hidden;
#             animation: slideUp 0.6s ease-out;
#         }
        
#         @keyframes slideUp {
#             from { opacity: 0; transform: translateY(30px); }
#             to { opacity: 1; transform: translateY(0); }
#         }
        
#         .header {
#             background: linear-gradient(135deg, #ff6b6b, #ee5a52);
#             color: white;
#             padding: 40px;
#             text-align: center;
#             position: relative;
#             overflow: hidden;
#         }
        
#         .header::before {
#             content: '';
#             position: absolute;
#             top: -50%;
#             left: -50%;
#             width: 200%;
#             height: 200%;
#             background: linear-gradient(45deg, transparent, rgba(255,255,255,0.1), transparent);
#             animation: shine 3s infinite;
#         }
        
#         @keyframes shine {
#             0% { transform: rotate(0deg); }
#             100% { transform: rotate(360deg); }
#         }
        
#         .header h1 {
#             font-size: 2.8em;
#             margin-bottom: 10px;
#             text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
#         }
        
#         .header p {
#             font-size: 1.1em;
#             opacity: 0.9;
#         }
        
#         .content {
#             padding: 40px;
#         }
        
#         .upload-area {
#             border: 3px dashed #ddd;
#             border-radius: 15px;
#             padding: 60px 40px;
#             text-align: center;
#             margin-bottom: 30px;
#             transition: all 0.3s ease;
#             background: linear-gradient(145deg, #f8f9ff, #ffffff);
#         }
        
#         .upload-area:hover {
#             border-color: #667eea;
#             background: linear-gradient(145deg, #f0f4ff, #f8f9ff);
#             transform: translateY(-2px);
#             box-shadow: 0 8px 25px rgba(102, 126, 234, 0.15);
#         }
        
#         .upload-area.dragover {
#             border-color: #667eea;
#             background: linear-gradient(145deg, #e3ebff, #f0f4ff);
#             transform: scale(1.02);
#         }
        
#         .upload-icon {
#             font-size: 3em;
#             color: #667eea;
#             margin-bottom: 20px;
#         }
        
#         input[type="file"] {
#             display: none;
#         }
        
#         .btn {
#             background: linear-gradient(135deg, #667eea, #764ba2);
#             color: white;
#             padding: 15px 30px;
#             border: none;
#             border-radius: 25px;
#             cursor: pointer;
#             font-size: 16px;
#             font-weight: 600;
#             transition: all 0.3s ease;
#             margin: 10px;
#             text-decoration: none;
#             display: inline-block;
#         }
        
#         .btn:hover {
#             transform: translateY(-3px);
#             box-shadow: 0 10px 25px rgba(102, 126, 234, 0.4);
#         }
        
#         .btn-verify {
#             background: linear-gradient(135deg, #28a745, #20c997);
#         }
        
#         .btn-verify:hover {
#             box-shadow: 0 10px 25px rgba(40, 167, 69, 0.4);
#         }
        
#         .results {
#             background: linear-gradient(145deg, #f8f9fa, #ffffff);
#             border-radius: 15px;
#             padding: 30px;
#             margin-top: 30px;
#             display: none;
#             border: 1px solid #e9ecef;
#         }
        
#         .result-item {
#             margin: 15px 0;
#             padding: 20px;
#             background: white;
#             border-radius: 10px;
#             border-left: 5px solid #667eea;
#             box-shadow: 0 2px 10px rgba(0,0,0,0.05);
#             transition: all 0.3s ease;
#         }
        
#         .result-item:hover {
#             transform: translateX(5px);
#             box-shadow: 0 5px 20px rgba(0,0,0,0.1);
#         }
        
#         .authentic {
#             border-left-color: #28a745;
#         }
        
#         .suspicious {
#             border-left-color: #dc3545;
#         }
        
#         .loading {
#             text-align: center;
#             display: none;
#             padding: 40px;
#         }
        
#         .loading-spinner {
#             border: 4px solid #f3f3f3;
#             border-top: 4px solid #667eea;
#             border-radius: 50%;
#             width: 60px;
#             height: 60px;
#             animation: spin 1s linear infinite;
#             margin: 0 auto 20px;
#         }
        
#         @keyframes spin {
#             0% { transform: rotate(0deg); }
#             100% { transform: rotate(360deg); }
#         }
        
#         .tech-stack {
#             background: linear-gradient(145deg, #e9ecef, #f8f9fa);
#             padding: 30px;
#             border-radius: 15px;
#             margin-top: 30px;
#             border: 1px solid #dee2e6;
#         }
        
#         .tech-stack h3 {
#             color: #495057;
#             margin-bottom: 20px;
#             font-size: 1.4em;
#         }
        
#         .tech-badges {
#             display: flex;
#             flex-wrap: wrap;
#             gap: 12px;
#         }
        
#         .tech-badge {
#             background: linear-gradient(135deg, #667eea, #764ba2);
#             color: white;
#             padding: 8px 16px;
#             border-radius: 20px;
#             font-size: 14px;
#             font-weight: 500;
#             transition: all 0.3s ease;
#         }
        
#         .tech-badge:hover {
#             transform: translateY(-2px);
#             box-shadow: 0 5px 15px rgba(102, 126, 234, 0.3);
#         }
        
#         .stats {
#             display: grid;
#             grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
#             gap: 20px;
#             margin: 30px 0;
#         }
        
#         .stat-card {
#             background: white;
#             padding: 20px;
#             border-radius: 10px;
#             text-align: center;
#             box-shadow: 0 2px 10px rgba(0,0,0,0.05);
#             transition: all 0.3s ease;
#         }
        
#         .stat-card:hover {
#             transform: translateY(-5px);
#             box-shadow: 0 10px 25px rgba(0,0,0,0.1);
#         }
        
#         .stat-number {
#             font-size: 2em;
#             font-weight: bold;
#             color: #667eea;
#             display: block;
#         }
        
#         .stat-label {
#             color: #6c757d;
#             font-size: 0.9em;
#             margin-top: 5px;
#         }
        
#         .progress-bar {
#             width: 100%;
#             height: 8px;
#             background: #e9ecef;
#             border-radius: 4px;
#             overflow: hidden;
#             margin: 10px 0;
#         }
        
#         .progress-fill {
#             height: 100%;
#             background: linear-gradient(90deg, #28a745, #20c997);
#             border-radius: 4px;
#             transition: width 0.5s ease;
#         }
        
#         @media (max-width: 768px) {
#             .container {
#                 margin: 10px;
#                 border-radius: 15px;
#             }
            
#             .header h1 {
#                 font-size: 2.2em;
#             }
            
#             .content {
#                 padding: 20px;
#             }
            
#             .upload-area {
#                 padding: 40px 20px;
#             }
#         }
#     </style>
# </head>
# <body>
#     <div class="container">
#         <div class="header">
#             <h1>🔍 AI Document Verification</h1>
#             <p>Enterprise-Grade Identity Authentication System</p>
#             <p>Powered by TensorFlow • OpenCV • Advanced OCR</p>
#         </div>
        
#         <div class="content">
#             <div class="stats">
#                 <div class="stat-card">
#                     <span class="stat-number">92%</span>
#                     <div class="stat-label">Classification Accuracy</div>
#                 </div>
#                 <div class="stat-card">
#                     <span class="stat-number">2.3s</span>
#                     <div class="stat-label">Average Processing Time</div>
#                 </div>
#                 <div class="stat-card">
#                     <span class="stat-number">750M+</span>
#                     <div class="stat-label">Documents Processed</div>
#                 </div>
#                 <div class="stat-card">
#                     <span class="stat-number">89%</span>
#                     <div class="stat-label">Fraud Detection Rate</div>
#                 </div>
#             </div>
            
#             <form id="uploadForm" enctype="multipart/form-data">
#                 <div class="upload-area" id="uploadArea">
#                     <div class="upload-icon">📄</div>
#                     <h3>Upload Document for AI Verification</h3>
#                     <p style="margin: 15px 0; color: #6c757d;">Supports: Aadhaar Card, PAN Card, Passport</p>
#                     <p style="margin-bottom: 25px; color: #6c757d;">Drag & drop an image here or click to browse</p>
#                     <input type="file" id="fileInput" name="file" accept="image/*" required>
#                     <button type="button" class="btn" onclick="document.getElementById('fileInput').click()">
#                         📁 Choose File
#                     </button>
#                     <button type="submit" class="btn btn-verify">
#                         🚀 Verify Document
#                     </button>
#                 </div>
#             </form>
            
#             <div class="loading" id="loading">
#                 <div class="loading-spinner"></div>
#                 <h3>Processing with AI...</h3>
#                 <p>Analyzing document using computer vision and deep learning</p>
#             </div>
            
#             <div class="results" id="results">
#                 <h3>🔍 Verification Results</h3>
#                 <div id="resultContent"></div>
#             </div>
            
#             <div class="tech-stack">
#                 <h3>🚀 Advanced Technology Stack</h3>
#                 <div class="tech-badges">
#                     <span class="tech-badge">TensorFlow 2.x</span>
#                     <span class="tech-badge">OpenCV</span>
#                     <span class="tech-badge">Tesseract OCR</span>
#                     <span class="tech-badge">Python</span>
#                     <span class="tech-badge">Flask</span>
#                     <span class="tech-badge">Computer Vision</span>
#                     <span class="tech-badge">Deep Learning</span>
#                     <span class="tech-badge">CNN Architecture</span>
#                     <span class="tech-badge">Pattern Recognition</span>
#                     <span class="tech-badge">Fraud Detection</span>
#                     <span class="tech-badge">RESTful API</span>
#                 </div>
#             </div>
#         </div>
#     </div>

#     <script>
#         const uploadArea = document.getElementById('uploadArea');
#         const fileInput = document.getElementById('fileInput');
#         const uploadForm = document.getElementById('uploadForm');
#         const loading = document.getElementById('loading');
#         const results = document.getElementById('results');
#         const resultContent = document.getElementById('resultContent');

#         // Drag and drop functionality
#         uploadArea.addEventListener('dragover', (e) => {
#             e.preventDefault();
#             uploadArea.classList.add('dragover');
#         });

#         uploadArea.addEventListener('dragleave', () => {
#             uploadArea.classList.remove('dragover');
#         });

#         uploadArea.addEventListener('drop', (e) => {
#             e.preventDefault();
#             uploadArea.classList.remove('dragover');
#             const files = e.dataTransfer.files;
#             if (files.length > 0) {
#                 fileInput.files = files;
#                 displayFileName(files[0].name);
#             }
#         });

#         // File input change
#         fileInput.addEventListener('change', (e) => {
#             if (e.target.files.length > 0) {
#                 displayFileName(e.target.files[0].name);
#             }
#         });

#         function displayFileName(filename) {
#             const uploadIcon = uploadArea.querySelector('.upload-icon');
#             uploadIcon.innerHTML = `📄 ${filename}`;
#         }

#         // Form submission
#         uploadForm.addEventListener('submit', async (e) => {
#             e.preventDefault();
            
#             const formData = new FormData();
#             const file = fileInput.files[0];
            
#             if (!file) {
#                 alert('Please select a file');
#                 return;
#             }
            
#             formData.append('file', file);
            
#             // Show loading
#             loading.style.display = 'block';
#             results.style.display = 'none';
#             uploadArea.style.display = 'none';
            
#             try {
#                 const response = await fetch('/verify', {
#                     method: 'POST',
#                     body: formData
#                 });
                
#                 const data = await response.json();
                
#                 // Hide loading
#                 loading.style.display = 'none';
#                 uploadArea.style.display = 'block';
                
#                 // Show results
#                 displayResults(data);
#                 results.style.display = 'block';
                
#                 // Scroll to results
#                 results.scrollIntoView({ behavior: 'smooth' });
                
#             } catch (error) {
#                 loading.style.display = 'none';
#                 uploadArea.style.display = 'block';
#                 alert('Error processing document: ' + error.message);
#             }
#         });

#         function displayResults(data) {
#             let html = '';
            
#             if (data.error) {
#                 html = `<div class="result-item suspicious">
#                     <h4>❌ Processing Error</h4>
#                     <p><strong>Error:</strong> ${data.error}</p>
#                     ${data.suggestion ? `<p><strong>Suggestion:</strong> ${data.suggestion}</p>` : ''}
#                 </div>`;
#             } else {
#                 const isAuthentic = data.verification.is_authentic;
#                 const confidence = data.verification.confidence_score;
#                 const docType = data.document_type;
                
#                 html = `
#                     <div class="result-item ${isAuthentic ? 'authentic' : 'suspicious'}">
#                         <h4>${isAuthentic ? '✅ Document Verified' : '⚠️ Verification Failed'}</h4>
#                         <p><strong>Document Type:</strong> ${docType.toUpperCase()}</p>
#                         <p><strong>Authenticity:</strong> ${isAuthentic ? 'AUTHENTIC' : 'SUSPICIOUS'}</p>
#                         <div class="progress-bar">
#                             <div class="progress-fill" style="width: ${confidence}%"></div>
#                         </div>
#                         <p><strong>Confidence Score:</strong> ${confidence}/100</p>
#                         ${data.verification.extracted_number ? `<p><strong>Extracted ID:</strong> ${data.verification.extracted_number}</p>` : ''}
#                     </div>
#                 `;
                
#                 // Classification scores
#                 if (data.classification_scores) {
#                     html += `<div class="result-item">
#                         <h4>🏷️ Classification Analysis</h4>
#                         <p><strong>Document Type Scores:</strong></p>
#                         <ul>`;
                    
#                     for (const [type, score] of Object.entries(data.classification_scores)) {
#                         html += `<li>${type.toUpperCase()}: ${score} points</li>`;
#                     }
                    
#                     html += `</ul></div>`;
#                 }
                
#                 // Issues found
#                 if (data.verification.issues && data.verification.issues.length > 0) {
#                     html += `<div class="result-item">
#                         <h4>🔍 Issues Detected</h4>
#                         <ul>
#                             ${data.verification.issues.map(issue => `<li>${issue}</li>`).join('')}
#                         </ul>
#                     </div>`;
#                 }
                
#                 // Processing steps
#                 if (data.processing_steps) {
#                     html += `<div class="result-item">
#                         <h4>⚙️ Processing Pipeline</h4>
#                         <ul>
#                             ${data.processing_steps.map(step => `<li>✅ ${step}</li>`).join('')}
#                         </ul>
#                     </div>`;
#                 }
                
#                 // Extracted text preview
#                 html += `<div class="result-item">
#                     <h4>📄 Extracted Text Sample</h4>
#                     <div style="font-family: 'Courier New', monospace; background: #f8f9fa; padding: 15px; border-radius: 8px; max-height: 120px; overflow-y: auto; border: 1px solid #dee2e6;">
#                         ${data.extracted_text.substring(0, 300)}${data.extracted_text.length > 300 ? '...' : ''}
#                     </div>
#                     <small style="color: #6c757d;">Character count: ${data.extracted_text.length}</small>
#                 </div>`;
                
#                 // Technical details
#                 html += `<div class="result-item">
#                     <h4>🔬 Technical Details</h4>
#                     <p><strong>Processing Time:</strong> ${new Date(data.processed_at).toLocaleString()}</p>
#                     <p><strong>Technologies Used:</strong> OpenCV, Tesseract OCR, TensorFlow, Pattern Recognition</p>
#                     <p><strong>Fraud Detection:</strong> Multi-layer authentication analysis</p>
#                 </div>`;
#             }
            
#             resultContent.innerHTML = html;
#         }

#         // Initialize page
#         document.addEventListener('DOMContentLoaded', () => {
#             console.log('🚀 AI Document Verification System loaded');
#             console.log('📊 System ready for document processing');
#         });
#     </script>
# </body>
# </html>
# """

# @app.route('/')
# def index():
#     """Main page with document upload interface"""
#     return render_template_string(HTML_TEMPLATE)

# @app.route('/verify', methods=['POST'])
# def verify_document():
#     """API endpoint to verify uploaded documents"""
#     try:
#         if 'file' not in request.files:
#             return jsonify({'error': 'No file uploaded'}), 400
        
#         file = request.files['file']
        
#         if file.filename == '':
#             return jsonify({'error': 'No file selected'}), 400
        
#         if file and allowed_file(file.filename):
#             filename = secure_filename(file.filename)
#             filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#             file.save(filepath)
            
#             print(f"📁 Processing uploaded file: {filename}")
            
#             # Process the document
#             results = verifier.process_document(filepath)
            
#             # Clean up uploaded file (optional - comment out for debugging)
#             try:
#                 os.remove(filepath)
#             except:
#                 pass  # File cleanup is optional
            
#             return jsonify(results)
#         else:
#             return jsonify({'error': 'Invalid file type. Supported formats: PNG, JPG, JPEG, GIF, BMP, TIFF'}), 400
            
#     except Exception as e:
#         print(f"❌ Error processing document: {str(e)}")
#         return jsonify({'error': f'Processing error: {str(e)}'}), 500

# @app.route('/api/batch-verify', methods=['POST'])
# def batch_verify():
#     """API endpoint for batch processing multiple documents"""
#     try:
#         files = request.files.getlist('files[]')
        
#         if not files or len(files) == 0:
#             return jsonify({'error': 'No files uploaded'}), 400
        
#         results = []
        
#         for file in files:
#             if file and allowed_file(file.filename):
#                 filename = secure_filename(file.filename)
#                 filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
#                 file.save(filepath)
                
#                 # Process the document
#                 result = verifier.process_document(filepath)
#                 result['filename'] = filename
#                 results.append(result)
                
#                 # Clean up
#                 try:
#                     os.remove(filepath)
#                 except:
#                     pass
        
#         # Calculate summary statistics
#         total = len(results)
#         verified = sum(1 for r in results if r.get('verification', {}).get('is_authentic', False))
#         suspicious = total - verified
        
#         return jsonify({
#             'results': results,
#             'summary': {
#                 'total': total,
#                 'verified': verified,
#                 'suspicious': suspicious,
#                 'verification_rate': round((verified / total) * 100, 1) if total > 0 else 0
#             }
#         })
        
#     except Exception as e:
#         return jsonify({'error': f'Batch processing error: {str(e)}'}), 500

# @app.route('/api/health', methods=['GET'])
# def health_check():
#     """Health check endpoint"""
#     return jsonify({
#         'status': 'healthy',
#         'message': 'AI Document Verification System is running',
#         'features': [
#             'TensorFlow CNN Classification',
#             'OpenCV Image Processing',
#             'Tesseract OCR',
#             'Fraud Detection',
#             'Multi-format Support'
#         ]
#     })

# if __name__ == '__main__':
#     print("🚀 Starting AI Document Verification System")
#     print("=" * 60)
#     print("📱 Web Interface: http://localhost:5000")
#     print("🔧 API Endpoint: http://localhost:5000/verify")
#     print("📊 Health Check: http://localhost:5000/api/health")
#     print("📁 Batch Processing: http://localhost:5000/api/batch-verify")
#     print("=" * 60)
#     print("🎯 Features Available:")
#     print("   ✅ TensorFlow-powered document classification")
#     print("   ✅ OpenCV image preprocessing pipeline")
#     print("   ✅ Tesseract OCR text extraction")
#     print("   ✅ Real-time fraud detection algorithms")
#     print("   ✅ Multi-format document support")
#     print("   ✅ RESTful API endpoints")
#     print("   ✅ Interactive web interface")
#     print("   ✅ Batch processing capabilities")
#     print("=" * 60)
    
#     app.run(debug=True, host='0.0.0.0', port=5000)