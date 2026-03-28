import fitz  # PyMuPDF
import re

# Function to extract text from the PDF
def extract_text_from_pdf(pdf_path):
    try:
        with fitz.open(pdf_path) as doc:
            return [page.get_text("text") for page in doc]
    except Exception as e:
        raise ValueError(f"Error reading PDF: {e}")

# Extract tracking IDs from a page using relevant keywords
def extract_tracking_ids(text):
    tracking_ids = []

    # Tracking ID: Shipment ID, Tracking Number, etc. We could also change or add new keywords
    tracking_matches = re.findall(r"(?:Tracking ID|Shipment ID|Tracking Number):\s*([\w\-]+)", text)
    if tracking_matches:
        tracking_ids.extend(tracking_matches)

    return tracking_ids

# Process the PDF and print the results
def process_pdf_and_print_results(pdf_path):
    all_texts = extract_text_from_pdf(pdf_path)
    for idx, text in enumerate(all_texts, start=1):
        result = extract_tracking_ids(text)

        # Skip pages with no tracking IDs
        if not result:
            continue

        print(f"\nPage {idx} - Tracking Information:")
        for tracking_id in result:
            print(f"Tracking ID: {tracking_id}")

# Testing the code on the sample PDF
sample_pdf_path = 'realistic_receipt_with_heading.pdf'
process_pdf_and_print_results(sample_pdf_path)
