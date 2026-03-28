# Auto Tracking Extractor / Logistics-Receipt-Parser 📦📄

An automated document processing utility designed to streamline supply chain operations. This tool processes large volumes of shipment receipts and extracts critical tracking information, regardless of the document's internal structure or naming conventions.

## 💼 Business Impact
Supply chain operations frequently deal with high volumes of shipment receipts in PDF format. Extracting crucial data like tracking numbers manually is highly inefficient and prone to human error due to inconsistent labeling across different vendors. This tool automates the extraction process, ensuring fast and reliable data retrieval regardless of the document's layout.

## 🛠 Key Features
* **Flexible Pattern Matching**: Utilizes regular expressions to dynamically identify various label formats (e.g., "Shipment ID", "Tracking Number").
* **Page-by-Page Processing**: Parses multi-page documents systematically to keep tracking IDs associated with their specific source pages.
* **High-Speed Parsing**: Leverages the `PyMuPDF` library for rapid text extraction from complex PDF structures.

## 🚀 Tech Stack
* **Language**: Python 3.x
* **Data Extraction**: `PyMuPDF` (fitz) for reading text from PDF files.
* **Pattern Recognition**: Python `re` module for identifying and extracting tracking IDs from the text.

## ⚙️ Installation & Usage

### 1. Setup Environment
Ensure your virtual environment is active, then install the required dependencies:

```bash
pip install -r requirements.txt
```

### 2. Run the Extractor
To process the shipment receipts, execute the main script:

```bash
python extraction.py
```

## 📊 Performance Analysis
This tool is built to scale linearly with document volume, making it suitable for processing large sets of documents.

* **Time Complexity**: $O(n \cdot m)$
  * Execution scales linearly based on the number of pages ($n$) and the average characters per page ($m$).
* **Space Complexity**: $O(n \cdot m)$
  * Memory footprint is kept proportional to the size of the text being processed per page.

---
Developed with ❤️ by [Abdullah Wahab](https://github.com/Abdullah-Wahab)