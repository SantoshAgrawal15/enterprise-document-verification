import sys
import os
from enhanced_document_verifier import ImprovedDocumentVerificationSystem
import json

def test_improved_document(image_path):
    """Test with the improved Aadhaar recognition system"""
    
    print("🚀 Improved AI Document Verification - Smart Aadhaar Recognition")
    print("=" * 70)
    
    if not os.path.exists(image_path):
        print(f"❌ Error: Image file not found: {image_path}")
        return
    
    # Initialize the improved system
    print("🧠 Initializing Smart Aadhaar Recognition System...")
    verifier = ImprovedDocumentVerificationSystem()
    print("✅ Improved system ready!")
    
    # Process the document
    results = verifier.process_document(image_path)
    
    # Display results
    print("\n" + "="*70)
    print("📊 IMPROVED VERIFICATION RESULTS")
    print("="*70)
    
    if 'error' in results:
        print(f"❌ Error: {results['error']}")
        if 'suggestion' in results:
            print(f"💡 Suggestion: {results['suggestion']}")
    else:
        # Main results with better formatting
        print(f"🏷️  Document Type: {results['document_type'].upper()}")
        
        is_authentic = results['verification']['is_authentic']
        confidence = results['verification']['confidence_score']
        
        # Color-coded results
        auth_emoji = "🟢" if is_authentic else "🔴"
        print(f"{auth_emoji} Authenticity: {'VERIFIED' if is_authentic else 'FAILED'}")
        
        # Visual confidence bar
        filled_bars = confidence // 5
        empty_bars = 20 - filled_bars
        confidence_bar = "█" * filled_bars + "░" * empty_bars
        
        confidence_color = "🟢" if confidence >= 70 else "🟡" if confidence >= 50 else "🔴"
        print(f"{confidence_color} Confidence: {confidence}/100 [{confidence_bar}]")
        
        # Smart-extracted number
        if results['verification']['extracted_number']:
            print(f"🔢 Smart-Extracted ID: {results['verification']['extracted_number']}")
        
        # Show Aadhaar analysis details
        if results.get('aadhaar_analysis'):
            aadhaar = results['aadhaar_analysis']
            print(f"🧠 Aadhaar Detection:")
            print(f"   📞 Number: {aadhaar['number']}")
            print(f"   🎯 Confidence: {aadhaar['confidence']}/100")
            print(f"   🔧 Method: {aadhaar['variant']} + {aadhaar['config']}")
        
        # Classification breakdown
        print(f"\n📈 Document Classification:")
        for doc_type, score in results['classification_scores'].items():
            bar_length = min(score // 5, 20)
            bar = "█" * bar_length + "░" * (20 - bar_length)
            winner = "👑" if score == max(results['classification_scores'].values()) and score > 30 else "  "
            print(f"   {winner} {doc_type.upper()}: {score:3d} [{bar}]")
        
        # Smart features used
        if results.get('smart_features'):
            print(f"\n🧠 Smart Features Applied:")
            for feature in results['smart_features']:
                print(f"   ✅ {feature}")
        
        # Issues if any
        if results['verification']['issues']:
            print(f"\n⚠️  Issues Detected:")
            for i, issue in enumerate(results['verification']['issues'], 1):
                print(f"   {i}. {issue}")
        else:
            print(f"\n✅ No issues detected - Clean verification!")
        
        # Show text quality
        text_len = len(results['extracted_text'])
        print(f"\n📄 Text Extraction Analysis:")
        print(f"   Length: {text_len} characters")
        
        if text_len > 200:
            quality = "🟢 Excellent"
        elif text_len > 100:
            quality = "🟡 Good"
        elif text_len > 50:
            quality = "🟠 Fair"
        else:
            quality = "🔴 Poor"
        
        print(f"   Quality: {quality}")
        
        # Show processing pipeline
        print(f"\n⚙️  Processing Pipeline:")
        for step in results['processing_steps']:
            print(f"   ✅ {step}")
    
    # Save results
    output_file = f"improved_result_{os.path.splitext(os.path.basename(image_path))[0]}.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\n💾 Results saved to: {output_file}")
    
    # Show debug files created
    debug_files = []
    if os.path.exists('aadhaar_candidates.json'):
        debug_files.append('aadhaar_candidates.json')
    if os.path.exists('ocr_debug_results.json'):
        debug_files.append('ocr_debug_results.json')
    
    if debug_files:
        print(f"🔍 Debug files created: {', '.join(debug_files)}")
    
    print(f"\n" + "="*70)
    print("🎉 Improved Verification Complete!")
    print("="*70)

def analyze_aadhaar_candidates():
    """Analyze the Aadhaar number candidates found"""
    if os.path.exists('aadhaar_candidates.json'):
        print("\n🔍 Aadhaar Candidate Analysis:")
        print("="*40)
        
        with open('aadhaar_candidates.json', 'r') as f:
            candidates = json.load(f)
        
        if not candidates:
            print("   No Aadhaar number candidates found")
            return
        
        print(f"   📊 Total candidates found: {len(candidates)}")
        
        # Sort by confidence
        candidates.sort(key=lambda x: x['confidence'], reverse=True)
        
        print(f"\n   🏆 Top candidates:")
        for i, candidate in enumerate(candidates[:5], 1):
            confidence = candidate['confidence']
            number = candidate['number']
            variant = candidate['variant']
            
            confidence_emoji = "🟢" if confidence > 50 else "🟡" if confidence > 30 else "🔴"
            print(f"      {i}. {confidence_emoji} {number} (Score: {confidence})")
            print(f"         Method: {variant}")
            
            # Show context snippet
            full_text = candidate.get('full_text', '')
            if number in full_text:
                start = max(0, full_text.find(number) - 30)
                end = min(len(full_text), full_text.find(number) + len(number) + 30)
                context = full_text[start:end].replace('\n', ' ')
                print(f"         Context: \"...{context}...\"")
            print()
        
        # Show statistics
        if len(candidates) > 1:
            confidence_scores = [c['confidence'] for c in candidates]
            avg_confidence = sum(confidence_scores) / len(confidence_scores)
            max_confidence = max(confidence_scores)
            
            print(f"   📈 Statistics:")
            print(f"      Average confidence: {avg_confidence:.1f}")
            print(f"      Highest confidence: {max_confidence}")
            
            # Show which extraction methods worked best
            method_performance = {}
            for candidate in candidates:
                method = candidate['variant']
                if method not in method_performance:
                    method_performance[method] = []
                method_performance[method].append(candidate['confidence'])
            
            print(f"\n   🔧 Best extraction methods:")
            for method, scores in method_performance.items():
                avg_score = sum(scores) / len(scores)
                max_score = max(scores)
                print(f"      {method}: Avg={avg_score:.1f}, Max={max_score}")

def show_recommendations(results):
    """Show specific recommendations based on results"""
    print(f"\n💡 Smart Recommendations:")
    print("="*30)
    
    if 'error' in results:
        print("   📸 Image Quality Issues:")
        print("      • Take photo in better lighting")
        print("      • Ensure Aadhaar card fills the frame")
        print("      • Avoid shadows and glare")
        print("      • Hold camera steady")
        return
    
    confidence = results.get('verification', {}).get('confidence_score', 0)
    aadhaar_analysis = results.get('aadhaar_analysis')
    
    if confidence >= 80:
        print("   ✅ Excellent results! No improvements needed.")
    elif confidence >= 60:
        print("   🟡 Good results with minor suggestions:")
        print("      • Image quality is acceptable")
        print("      • Consider better lighting for even higher accuracy")
    else:
        print("   🔴 Results need improvement:")
        
        if not aadhaar_analysis or aadhaar_analysis.get('confidence', 0) < 30:
            print("      • Aadhaar number not clearly detected")
            print("      • Focus on the bottom section with the number")
            print("      • Ensure the '5463 4275 8608' text is sharp")
        
        text_length = len(results.get('extracted_text', ''))
        if text_length < 100:
            print("      • Very little text extracted")
            print("      • Check if image is blurry or too small")
            print("      • Try scanning instead of photographing")
        
        issues = results.get('verification', {}).get('issues', [])
        if issues:
            print("      • Specific issues found:")
            for issue in issues:
                print(f"        - {issue}")
    
    print(f"\n   🎯 For your specific Aadhaar card:")
    print(f"      • Expected number: 5463 4275 8608")
    print(f"      • Expected name: Santosh Agrawal")
    print(f"      • The number appears twice on the card")
    print(f"      • Focus on clear, well-lit photos")

def main():
    if len(sys.argv) < 2:
        print("🚀 Improved AI Document Verification - Smart Aadhaar Test")
        print("=" * 65)
        print("Usage: python test_improved_document.py <image_filename>")
        print("\nThis improved system features:")
        print("  🧠 Smart Aadhaar number detection")
        print("  🎯 Context-aware extraction")
        print("  📊 Confidence-based selection")
        print("  🔍 Multiple candidate analysis")
        print("  📸 Document-specific preprocessing")
        
        print("\nExamples:")
        print("  python test_improved_document.py aadhaar_card.jpg")
        print("  python test_improved_document.py photo_2025-08-13_21-50-02.jpg")
        
        print("\n💡 Expected improvements:")
        print("  • Better Aadhaar number extraction")
        print("  • Higher confidence scores")
        print("  • More accurate document classification")
        print("  • Detailed analysis of extraction methods")
        
        print("\n" + "="*65)
        return
    
    image_path = sys.argv[1]
    
    # Test the improved system
    test_improved_document(image_path)
    
    # Analyze candidates if available
    analyze_aadhaar_candidates()
    
    # Load results for recommendations
    try:
        result_file = f"improved_result_{os.path.splitext(os.path.basename(image_path))[0]}.json"
        with open(result_file, 'r') as f:
            results = json.load(f)
        show_recommendations(results)
    except:
        pass

if __name__ == "__main__":
    main()# import sys
# import os
# from enhanced_document_verifier import DocumentVerificationSystem
# import json
# import cv2

# def test_real_document(image_path):
#     """Test with real document images - enhanced for better results"""
    
#     print("🔍 Enhanced AI Document Verification - Real Document Test")
#     print("=" * 70)
    
#     # Check if image exists
#     if not os.path.exists(image_path):
#         print(f"❌ Error: Image file not found: {image_path}")
#         return
    
#     # Display image info
#     try:
#         img = cv2.imread(image_path)
#         if img is not None:
#             height, width = img.shape[:2]
#             print(f"📸 Image info: {width}x{height} pixels")
            
#             # Check if image is too small
#             if width < 200 or height < 100:
#                 print("⚠️  Warning: Image is quite small, OCR may struggle")
            
#             # Check if image is very large
#             if width > 2000 or height > 1500:
#                 print("ℹ️  Info: Large image detected, will be resized for processing")
        
#     except Exception as e:
#         print(f"⚠️  Could not analyze image: {e}")
    
#     # Initialize the enhanced verification system
#     print("\n🚀 Initializing Enhanced AI Document Verification System...")
#     verifier = DocumentVerificationSystem()
#     print("✅ Enhanced system initialized!")
    
#     # Process the document
#     print(f"\n📄 Processing real document: {os.path.basename(image_path)}")
#     print("🔄 This may take longer due to multiple OCR attempts...")
    
#     results = verifier.process_document(image_path)
    
#     # Display comprehensive results
#     print("\n" + "="*70)
#     print("📊 ENHANCED VERIFICATION RESULTS")
#     print("="*70)
    
#     if 'error' in results:
#         print(f"❌ Error: {results['error']}")
#         if 'suggestion' in results:
#             print(f"💡 Suggestion: {results['suggestion']}")
#         if 'debug_info' in results:
#             print(f"🔧 Debug: {results['debug_info']}")
            
#         # Show OCR debug results if available
#         if os.path.exists('ocr_debug_results.json'):
#             print(f"\n🔍 OCR Debug Results:")
#             with open('ocr_debug_results.json', 'r') as f:
#                 debug_data = json.load(f)
            
#             print(f"📊 Total OCR attempts: {len(debug_data)}")
            
#             # Show top 3 results
#             debug_data.sort(key=lambda x: x['score'], reverse=True)
#             for i, result in enumerate(debug_data[:3]):
#                 print(f"  {i+1}. {result['variant']} - Score: {result['score']}")
#                 print(f"     Text: '{result['text'][:80]}...'")
#     else:
#         # Main results
#         print(f"🏷️  Document Type: {results['document_type'].upper()}")
        
#         # Color-coded authenticity
#         auth_color = "🟢" if results['verification']['is_authentic'] else "🔴"
#         print(f"{auth_color} Authentic: {results['verification']['is_authentic']}")
        
#         confidence = results['verification']['confidence_score']
#         confidence_bar = "█" * (confidence // 5) + "░" * (20 - confidence // 5)
#         print(f"🎯 Confidence: {confidence}/100 [{confidence_bar}]")
        
#         if results['verification']['extracted_number']:
#             print(f"🔢 Extracted ID: {results['verification']['extracted_number']}")
        
#         # Enhanced classification scores
#         print(f"\n📈 Classification Analysis:")
#         max_score = max(results['classification_scores'].values())
#         for doc_type, score in results['classification_scores'].items():
#             bar = "█" * (score // 5) if score > 0 else "░"
#             indicator = "👑" if score == max_score and score > 20 else "  "
#             print(f"   {indicator} {doc_type.upper()}: {score} points [{bar}]")
        
#         # Issues analysis
#         if results['verification']['issues']:
#             print(f"\n⚠️  Issues Analysis ({len(results['verification']['issues'])}):")
#             for i, issue in enumerate(results['verification']['issues'], 1):
#                 print(f"   {i}. {issue}")
#         else:
#             print(f"\n✅ No issues detected!")
        
#         # Text extraction quality
#         text_length = len(results['extracted_text'])
#         print(f"\n📄 Text Extraction Quality:")
#         print(f"   Characters extracted: {text_length}")
        
#         if text_length > 100:
#             print(f"   Quality: 🟢 Excellent")
#         elif text_length > 50:
#             print(f"   Quality: 🟡 Good")
#         elif text_length > 20:
#             print(f"   Quality: 🟠 Fair")
#         else:
#             print(f"   Quality: 🔴 Poor")
        
#         # Show extracted text with formatting
#         print(f"\n📝 Extracted Text:")
#         text_lines = results['extracted_text'].split()
#         formatted_text = ' '.join(text_lines)
        
#         # Highlight potential ID numbers
#         highlighted_text = formatted_text
#         import re
        
#         # Highlight Aadhaar numbers
#         highlighted_text = re.sub(r'(\d{4}\s?\d{4}\s?\d{4})', r'🔢[\1]', highlighted_text)
#         # Highlight PAN numbers
#         highlighted_text = re.sub(r'([A-Z]{5}[0-9]{4}[A-Z])', r'🆔[\1]', highlighted_text)
#         # Highlight Passport numbers
#         highlighted_text = re.sub(r'([A-Z]\d{7})', r'📘[\1]', highlighted_text)
        
#         print(f"   \"{highlighted_text[:300]}{'...' if len(highlighted_text) > 300 else ''}\"")
        
#         # Processing details
#         print(f"\n🔧 Processing Pipeline:")
#         for step in results['processing_steps']:
#             print(f"   ✅ {step}")
        
#         print(f"\n⏰ Processed at: {results['processed_at']}")
        
#         if 'image_analysis' in results:
#             print(f"🖼️  {results['image_analysis']}")
    
#     # Save detailed results
#     output_file = f"enhanced_result_{os.path.splitext(os.path.basename(image_path))[0]}.json"
#     with open(output_file, 'w') as f:
#         json.dump(results, f, indent=2, default=str)
    
#     print(f"\n💾 Detailed results saved to: {output_file}")
    
#     # Recommendations
#     print(f"\n💡 Recommendations:")
#     if 'error' in results:
#         print(f"   • Try taking a clearer photo with better lighting")
#         print(f"   • Ensure the document fills most of the frame")
#         print(f"   • Avoid shadows and reflections")
#         print(f"   • Use a higher resolution camera")
#     elif results['verification']['confidence_score'] < 60:
#         print(f"   • Image quality could be improved")
#         print(f"   • Consider retaking the photo")
#         print(f"   • Ensure all text is clearly visible")
#     else:
#         print(f"   • ✅ Good image quality detected")
#         print(f"   • Document verification successful")
    
#     print(f"\n" + "="*70)
#     print("🎉 Enhanced Verification Complete!")
#     print("="*70)

# def analyze_failed_ocr():
#     """Analyze why OCR might have failed"""
#     if os.path.exists('ocr_debug_results.json'):
#         print("\n🔍 OCR Failure Analysis:")
#         with open('ocr_debug_results.json', 'r') as f:
#             debug_data = json.load(f)
        
#         if not debug_data:
#             print("   No OCR attempts recorded")
#             return
        
#         # Sort by score
#         debug_data.sort(key=lambda x: x['score'], reverse=True)
        
#         print(f"   📊 Total attempts: {len(debug_data)}")
#         print(f"   🏆 Best score: {debug_data[0]['score']}")
#         print(f"   📝 Best text length: {debug_data[0]['length']}")
        
#         # Show best few attempts
#         print("\n   🔝 Top OCR Results:")
#         for i, result in enumerate(debug_data[:5]):
#             print(f"      {i+1}. {result['variant']} | Score: {result['score']} | Length: {result['length']}")
#             if result['text']:
#                 preview = result['text'][:60].replace('\n', ' ')
#                 print(f"         Text: \"{preview}{'...' if len(result['text']) > 60 else ''}\"")
        
#         # Common failure patterns
#         all_text = ' '.join([r['text'] for r in debug_data if r['text']])
#         if len(all_text) < 20:
#             print("\n   ❌ Possible issues:")
#             print("      • Very low text extraction across all methods")
#             print("      • Image may be too blurry or low resolution")
#             print("      • Text may be too small or stylized")
#             print("      • Background interference")
        
#         # Statistics about text quality
#         if debug_data:
#             avg_length = sum(r['length'] for r in debug_data) / len(debug_data)
#             avg_score = sum(r['score'] for r in debug_data) / len(debug_data)
#             print(f"\n   📊 Statistics:")
#             print(f"      Average text length: {avg_length:.1f}")
#             print(f"      Average quality score: {avg_score:.1f}")
            
#             # Show which variants performed best
#             variant_scores = {}
#             for result in debug_data:
#                 variant = result['variant']
#                 if variant not in variant_scores:
#                     variant_scores[variant] = []
#                 variant_scores[variant].append(result['score'])
            
#             print(f"\n   🏆 Best performing variants:")
#             for variant, scores in variant_scores.items():
#                 avg_score = sum(scores) / len(scores)
#                 max_score = max(scores)
#                 print(f"      {variant}: Avg={avg_score:.1f}, Max={max_score}")

# def create_troubleshooting_tips():
#     """Provide troubleshooting tips based on common issues"""
#     print("\n🛠️  Troubleshooting Tips:")
#     print("="*50)
    
#     print("\n📸 Image Quality Issues:")
#     print("   • Resolution: Use at least 600x400 pixels")
#     print("   • Lighting: Ensure even, bright lighting")
#     print("   • Focus: Make sure text is sharp and clear")
#     print("   • Angle: Take photo straight-on, not tilted")
#     print("   • Distance: Fill frame with document, but don't crop text")
    
#     print("\n🔍 OCR Improvement Tips:")
#     print("   • Contrast: Ensure good contrast between text and background")
#     print("   • Shadows: Avoid shadows falling on the document")
#     print("   • Reflection: Prevent glare from lighting or camera flash")
#     print("   • Background: Use a plain, contrasting background")
#     print("   • Stability: Hold camera steady or use a tripod")
    
#     print("\n📄 Document-Specific Tips:")
#     print("   • Aadhaar: Ensure the 12-digit number is clearly visible")
#     print("   • PAN: Make sure the 10-character alphanumeric code is readable")
#     print("   • Passport: Verify the passport number area is not obscured")
#     print("   • Sample Cards: System recognizes common sample numbers")
    
#     print("\n🔧 Technical Solutions:")
#     print("   • Try different image formats (PNG often works better than JPG)")
#     print("   • Scan instead of photographing if possible")
#     print("   • Use image editing to enhance contrast before uploading")
#     print("   • Crop the image to focus on text areas")

# def show_sample_results():
#     """Show what good results look like"""
#     print("\n✅ Example of Good Results:")
#     print("="*40)
#     print("🏷️  Document Type: AADHAAR")
#     print("🟢 Authentic: True") 
#     print("🎯 Confidence: 85/100 [█████████████████░░░]")
#     print("🔢 Extracted ID: 4444 3333 2222")
#     print("📈 Classification Analysis:")
#     print("   👑 AADHAAR: 85 points [█████████████████]")
#     print("   📄 Text Quality: 🟢 Excellent (120 characters)")
#     print("   ✅ No issues detected!")

# def test_system_health():
#     """Test if the system components are working"""
#     print("\n🔧 System Health Check:")
#     print("="*30)
    
#     try:
#         # Test imports
#         from enhanced_document_verifier import DocumentVerificationSystem
#         print("✅ Enhanced document verifier: OK")
        
#         # Test Tesseract
#         import pytesseract
#         print("✅ Tesseract OCR: OK")
        
#         # Test OpenCV
#         import cv2
#         print("✅ OpenCV: OK")
        
#         # Test TensorFlow
#         import tensorflow as tf
#         print("✅ TensorFlow: OK")
        
#         # Test PIL
#         from PIL import Image, ImageEnhance
#         print("✅ PIL/Pillow: OK")
        
#         print("\n🎉 All systems operational!")
#         return True
        
#     except ImportError as e:
#         print(f"❌ Import error: {e}")
#         return False
#     except Exception as e:
#         print(f"❌ System error: {e}")
#         return False

# def main():
#     if len(sys.argv) < 2:
#         print("🔍 Enhanced AI Document Verification - Test Script")
#         print("=" * 60)
#         print("Usage: python test_real_document.py <image_filename>")
#         print("\nExamples:")
#         print("  python test_real_document.py aadhaar_card.jpg")
#         print("  python test_real_document.py pan_card.png")
#         print("  python test_real_document.py passport.jpeg")
        
#         # Show system health
#         print("\n🔧 Checking system health...")
#         if test_system_health():
#             create_troubleshooting_tips()
#             show_sample_results()
        
#         print("\n💡 Quick Start:")
#         print("  1. Take a clear photo of your document")
#         print("  2. Save it in this folder")
#         print("  3. Run: python test_real_document.py <filename>")
#         print("\n" + "="*60)
#         return
    
#     image_path = sys.argv[1]
    
#     # Run system health check first
#     if not test_system_health():
#         print("\n❌ System health check failed!")
#         print("Please fix the above issues before testing documents.")
#         return
    
#     # Test the document
#     test_real_document(image_path)
    
#     # Additional analysis if verification failed
#     if os.path.exists('ocr_debug_results.json'):
#         analyze_failed_ocr()
    
#     # Show tips if results were poor
#     try:
#         with open(f"enhanced_result_{os.path.splitext(os.path.basename(image_path))[0]}.json", 'r') as f:
#             results = json.load(f)
            
#         if 'error' in results or (results.get('verification', {}).get('confidence_score', 0) < 50):
#             create_troubleshooting_tips()
#     except:
#         pass

# if __name__ == "__main__":
#     main()# import sys
# import os
# from document_verifier import DocumentVerificationSystem
# import json

# def test_with_real_image(image_path):
#     """Test the document verification system with a real image"""
    
#     print("🔍 AI Document Verification System - Image Test")
#     print("=" * 60)
    
#     # Check if image exists
#     if not os.path.exists(image_path):
#         print(f"❌ Error: Image file not found: {image_path}")
#         print("\n💡 Usage: python test_with_image.py <image_filename>")
#         print("Example: python test_with_image.py sample_aadhaar.jpg")
#         return
    
#     # Initialize the verification system
#     print("🚀 Initializing AI Document Verification System...")
#     verifier = DocumentVerificationSystem()
#     print("✅ System initialized successfully!")
    
#     # Process the document
#     print(f"\n📄 Processing image: {os.path.basename(image_path)}")
#     results = verifier.process_document(image_path)
    
#     # Display results
#     print("\n" + "="*60)
#     print("📊 VERIFICATION RESULTS")
#     print("="*60)
    
#     if 'error' in results:
#         print(f"❌ Error: {results['error']}")
#         if 'suggestion' in results:
#             print(f"💡 Suggestion: {results['suggestion']}")
#     else:
#         # Main results
#         print(f"🏷️  Document Type: {results['document_type'].upper()}")
#         print(f"✅ Authentic: {results['verification']['is_authentic']}")
#         print(f"🎯 Confidence Score: {results['verification']['confidence_score']}/100")
        
#         if results['verification']['extracted_number']:
#             print(f"🔢 Extracted ID: {results['verification']['extracted_number']}")
        
#         # Classification scores
#         print(f"\n📈 Classification Scores:")
#         for doc_type, score in results['classification_scores'].items():
#             print(f"   {doc_type.upper()}: {score} points")
        
#         # Issues (if any)
#         if results['verification']['issues']:
#             print(f"\n⚠️  Issues Found ({len(results['verification']['issues'])}):")
#             for i, issue in enumerate(results['verification']['issues'], 1):
#                 print(f"   {i}. {issue}")
        
#         # Extracted text preview
#         text_preview = results['extracted_text'][:200]
#         print(f"\n📄 Extracted Text Preview:")
#         print(f"   \"{text_preview}{'...' if len(results['extracted_text']) > 200 else ''}\"")
#         print(f"   Total characters: {len(results['extracted_text'])}")
        
#         # Processing details
#         print(f"\n🔧 Processing Pipeline:")
#         if 'processing_steps' in results:
#             for step in results['processing_steps']:
#                 print(f"   ✅ {step}")
        
#         print(f"\n⏰ Processed at: {results['processed_at']}")
    
#     # Save detailed results to JSON file
#     output_file = f"verification_result_{os.path.splitext(os.path.basename(image_path))[0]}.json"
#     with open(output_file, 'w') as f:
#         json.dump(results, f, indent=2, default=str)
    
#     print(f"\n💾 Detailed results saved to: {output_file}")
    
#     print("\n" + "="*60)
#     print("🎉 Verification Complete!")
#     print("="*60)

# def create_sample_images():
#     """Create sample test images for demonstration"""
#     from PIL import Image, ImageDraw, ImageFont
    
#     samples = {
#         'sample_aadhaar.png': {
#             'text': 'GOVERNMENT OF INDIA\n1234 5678 9012\nJOHN DOE\nMALE\nDOB: 01/01/1990',
#             'color': (0, 0, 139)
#         },
#         'sample_pan.png': {
#             'text': 'INCOME TAX DEPARTMENT\nPERMANENT ACCOUNT NUMBER\nABCDE1234F\nJOHN DOE',
#             'color': (139, 0, 0)
#         },
#         'sample_passport.png': {
#             'text': 'REPUBLIC OF INDIA\nPASSPORT\nA1234567\nJOHN DOE\nIMMIGRATION',
#             'color': (0, 100, 0)
#         }
#     }
    
#     print("📝 Creating sample test images...")
    
#     for filename, data in samples.items():
#         # Create image
#         img = Image.new('RGB', (400, 250), color='white')
#         draw = ImageDraw.Draw(img)
        
#         # Add text
#         lines = data['text'].split('\n')
#         y_pos = 30
#         for line in lines:
#             draw.text((20, y_pos), line, fill=data['color'])
#             y_pos += 30
        
#         # Save image
#         img.save(filename)
#         print(f"✅ Created: {filename}")
    
#     print(f"\n💡 Test with: python test_with_image.py sample_aadhaar.png")

# def main():
#     if len(sys.argv) < 2:
#         print("🔍 AI Document Verification System - Test Script")
#         print("=" * 50)
#         print("Usage: python test_with_image.py <image_filename>")
#         print("\nExamples:")
#         print("  python test_with_image.py sample_aadhaar.jpg")
#         print("  python test_with_image.py my_document.png")
#         print("\n" + "="*50)
        
#         # Ask if user wants to create sample images
#         response = input("🎨 Create sample test images? (y/n): ").lower().strip()
#         if response == 'y' or response == 'yes':
#             create_sample_images()
#         else:
#             print("\n💡 Please provide an image file to test with.")
#         return
    
#     image_path = sys.argv[1]
#     test_with_real_image(image_path)

# if __name__ == "__main__":
#     main()