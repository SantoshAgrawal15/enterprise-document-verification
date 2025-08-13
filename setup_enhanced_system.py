#!/usr/bin/env python3
"""
Setup script for Enhanced AI Document Verification System
This script ensures all components are properly installed and configured
"""

import os
import sys
import subprocess

def check_file_exists(filename, description):
    """Check if required file exists"""
    if os.path.exists(filename):
        print(f"✅ {description}: Found")
        return True
    else:
        print(f"❌ {description}: Missing")
        return False

def check_python_packages():
    """Check if all required Python packages are installed"""
    required_packages = [
        ('cv2', 'opencv-python'),
        ('numpy', 'numpy'),
        ('pytesseract', 'pytesseract'),
        ('PIL', 'Pillow'),
        ('tensorflow', 'tensorflow'),
        ('flask', 'flask'),
        ('werkzeug', 'werkzeug')
    ]
    
    missing_packages = []
    
    for package, pip_name in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}: OK")
        except ImportError:
            print(f"❌ {package}: Missing")
            missing_packages.append(pip_name)
    
    return missing_packages

def check_tesseract():
    """Check Tesseract OCR installation"""
    try:
        import pytesseract
        
        # Try to run tesseract
        pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
        
        # Test with a simple image
        from PIL import Image
        import numpy as np
        
        # Create a simple test image
        test_img = Image.new('RGB', (100, 50), color='white')
        
        # Try OCR
        text = pytesseract.image_to_string(test_img)
        print("✅ Tesseract OCR: Working")
        return True
        
    except Exception as e:
        print(f"❌ Tesseract OCR: Error - {e}")
        return False

def create_required_directories():
    """Create required directories"""
    directories = ['uploads', 'test_images', 'results']
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"📁 Created directory: {directory}")
        else:
            print(f"✅ Directory exists: {directory}")

def test_enhanced_system():
    """Test the enhanced document verification system"""
    try:
        from enhanced_document_verifier import DocumentVerificationSystem
        
        print("🧪 Testing enhanced system...")
        verifier = DocumentVerificationSystem()
        
        # Test CNN model creation
        model = verifier.create_cnn_classifier()
        print(f"✅ CNN Model: {model.count_params():,} parameters")
        
        # Test pattern recognition
        test_text = "GOVERNMENT OF INDIA 4444 3333 2222 SAMPLE"
        doc_type, scores = verifier.classify_document_type(test_text)
        
        if doc_type == 'aadhaar':
            print("✅ Pattern Recognition: Working")
        else:
            print("⚠️  Pattern Recognition: Unexpected result")
        
        return True
        
    except Exception as e:
        print(f"❌ Enhanced System: Error - {e}")
        return False

def main():
    print("🚀 Enhanced AI Document Verification System - Setup Check")
    print("=" * 70)
    
    all_good = True
    
    # Check required files
    print("\n📁 Checking Required Files:")
    files_to_check = [
        ('enhanced_document_verifier.py', 'Enhanced Document Verifier'),
        ('test_real_document.py', 'Real Document Test Script'),
        ('app.py', 'Flask Web Application')
    ]
    
    for filename, description in files_to_check:
        if not check_file_exists(filename, description):
            all_good = False
    
    # Check Python packages
    print("\n📦 Checking Python Packages:")
    missing_packages = check_python_packages()
    
    if missing_packages:
        all_good = False
        print(f"\n❌ Missing packages detected!")
        print("Run this command to install them:")
        print(f"pip install {' '.join(missing_packages)}")
    
    # Check Tesseract
    print("\n🔧 Checking Tesseract OCR:")
    if not check_tesseract():
        all_good = False
        print("💡 Install Tesseract from: https://github.com/UB-Mannheim/tesseract/wiki")
    
    # Create directories
    print("\n📁 Setting up Directories:")
    create_required_directories()
    
    # Test system if everything looks good
    if all_good:
        print("\n🧪 Testing Enhanced System:")
        if test_enhanced_system():
            print("\n🎉 System Setup Complete!")
            print("=" * 50)
            print("✅ All components are working correctly")
            print("\n🚀 Ready to test documents:")
            print("   python test_real_document.py <your_image.jpg>")
            print("\n🌐 Or start the web interface:")
            print("   python app.py")
            print("   Then open: http://localhost:5000")
        else:
            all_good = False
    
    if not all_good:
        print("\n❌ Setup Issues Detected!")
        print("Please fix the above issues before proceeding.")
        print("\n💡 Common Solutions:")
        print("• Install missing packages: pip install <package_name>")
        print("• Download missing files from the artifacts")
        print("• Install Tesseract OCR for Windows")
        print("• Check file paths and permissions")
    
    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()