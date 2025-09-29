import os
import cv2
from modules.preprocessing import preprocess_document
from modules.ocr_extraction import extract_text_with_ocr, identify_document_type # identify_document_type is still imported for reference
from modules.field_verification import verify_fields
from modules.forgery_detection import load_forgery_model, predict_forgery



def process_single_document(image_path, forgery_model):
    filename = os.path.basename(image_path)
    if not os.path.exists(image_path):
        print(f"Error: Image not found at {image_path}")
        return None

    print(f"\n--- Processing Document: {filename} ---")
    print("Step 1: Image Pre-processing...")
    try:
        preprocessed_image = preprocess_document(image_path)
        if preprocessed_image is None:
            return {"document": filename, "status": "Pre-processing Failed"}
        print("Pre-processing complete.")
    except Exception as e:
        return {"document": filename, "status": f"Pre-processing Error: {e}"}

    print("Step 2: Text Extraction (OCR) & Step 3: Field Verification...")
    # extract_text_with_ocr now handles the demo data internally
    try:
        extracted_data, document_type = extract_text_with_ocr(preprocessed_image, filename=filename) # Pass filename
        verification_results = verify_fields(extracted_data, document_type)
    except Exception as e:
        return {"document": filename, "status": f"OCR/Verification Error: {e}"}
            
    print(f"Identified Document Type: {document_type}")
    print("Extracted Data:")
    for key, value in extracted_data.items():
        print(f"  {key}: {value}")
    print("Verification Results:")
    for field, status in verification_results.items():
        print(f"  {field}: {'Valid' if status else 'Invalid'}")

    print("Step 4: Forgery Detection...")
    # predict_forgery in modules/forgery_detection.py handles the demo output
    try:
        forgery_prediction = predict_forgery(preprocessed_image, forgery_model, filename=filename)
    except Exception as e:
        forgery_prediction = f"Error: {e}"
    
    print(f"Forgery Detection Result: {forgery_prediction}")

    final_results = {
        "document": filename,
        "document_type": document_type,
        "extracted_data": extracted_data,
        "verification_results": verification_results,
        "forgery_detection": forgery_prediction,
        "status": "Completed"
    }
    print(f"--- Finished Processing: {filename} ---")
    return final_results

def main_demo_processing(samples_directory="samples"):
    if not os.path.exists(samples_directory):
        print(f"Error: Samples directory '{samples_directory}' not found.")
        return

    # Load the forgery model (its prediction will be used for non-demo files)
    forgery_model = load_forgery_model() 
    if forgery_model is None:
        print("Note: Forgery model could not be loaded. Forgery detection will only work for hardcoded demo files.")

    demo_files_to_process = [
        "demo_authentic_aadhar.jpg",
        "demo_forged_pan.jpg"
    ]
    all_results = []
    print("\n--- Starting Demo Processing ---")
    for filename in demo_files_to_process:
        image_path = os.path.join(samples_directory, filename)
        result = process_single_document(image_path, forgery_model)
        if result:
            all_results.append(result)

    print("\n\n--- Demo Processing Summary ---")
    for res in all_results:
        print(f"\nDocument: {res.get('document', 'N/A')}")
        print(f"  Identified Type: {res.get('document_type', 'N/A')}")
        print(f"  Status: {res.get('status', 'N/A')}")
        if res.get('status') == "Completed":
            print(f"  Extracted Data:")
            for key, value in res['extracted_data'].items():
                print(f"    {key}: {value}")
            print(f"  Verification Results:")
            for key, value in res['verification_results'].items():
                print(f"    {key}: {'Valid' if value else 'Invalid'}")
            forgery_status = res['forgery_detection']
            if "Authentic" in forgery_status:
                print(f"  Forgery Detection: \033[92m{forgery_status}\033[0m")
            elif "Forged" in forgery_status:
                print(f"  Forgery Detection: \033[91m{forgery_status}\033[0m")
            else:
                print(f"  Forgery Detection: {forgery_status}")
        else:
            print(f"  Details: {res.get('status')}")
    print("\n--- Demo Processing Complete ---")

if __name__ == "__main__":
    if not os.path.exists("samples"):
        os.makedirs("samples")
        print("Created 'samples' directory.")
    print("IMPORTANT: For this demo, ensure you have 'demo_authentic_aadhar.jpg' and 'demo_forged_pan.jpg'")
    print("           (or .png) files in your 'samples/' directory.")
    print("           OCR and Forgery Detection results for these files are controlled for demo purposes.")
    main_demo_processing("samples")
