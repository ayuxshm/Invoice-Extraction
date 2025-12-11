# 📄 AI-Powered Invoice Extractor

This project is a web application built with **Flask** that allows users to upload an invoice PDF, extracts text using **Google Cloud Vision API** (via `pdf2image` for conversion), and then uses the **OpenAI GPT-4** model to extract structured invoice details into a JSON format. The extracted data is then displayed on the webpage and can be read aloud using the browser's **SpeechSynthesis** feature.

## 🚀 Features

* **PDF Upload:** Simple web interface to upload invoice PDF files.
* **OCR:** Uses Google Cloud Vision API to accurately extract text from the PDF pages.
* **Data Extraction:** Leverages OpenAI's GPT-4 to convert unstructured text into a highly structured JSON format.
* **Web Display:** Displays extracted fields (Invoice Number, Total Amount, Taxes, etc.) in a clean, read-only form.
* **Text-to-Speech:** Includes a feature to audibly read the extracted details for accessibility and quick verification.
* **Technology Stack:** Python (Flask), HTML/Tailwind CSS, JavaScript.

## ⚙️ Prerequisites

Before running the application, ensure you have the following installed and configured:

1.  **Python 3**
2.  **Poppler:** Required by `pdf2image` for PDF processing.
    * The project structure suggests you already have a `poppler-24.08.0\library\bin` folder. Ensure the path in `process_invoice.py` is correct for your system.
3.  **Google Cloud Project & API Key:**
    * Enable the **Cloud Vision API**.
    * Download your service account key file (e.g., `googlevision.json`) and place it in the project root.
4.  **OpenAI API Key:**
    * Obtain an API key from OpenAI.

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    # Assuming you have your project files in a directory
    # If not, create the files as provided
    ```

2.  **Install Python dependencies:**
    ```bash
    pip install Flask pdf2image openai google-cloud-vision
    ```

3.  **Configure API Keys and Paths:**

    * **Google Cloud Vision:** Make sure the path to your service account key file in `process_invoice.py` is correct:
        ```python
        # process_invoice.py
        GOOGLE_CLOUD_KEY = "C:/Users/Admin/Desktop/Invoice ELIT/googlevision.json" # <--- UPDATE THIS PATH
        # ...
        ```

    * **OpenAI:** Update your API key in `process_invoice.py`:
        ```python
        # process_invoice.py
        OPENAI_API_KEY = "" # <--- INSERT YOUR OPENAI API KEY HERE
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        ```

    * **Poppler Path (if necessary):** Verify the `poppler_path` in `process_invoice.py` matches your Poppler installation directory:
        ```python
        # process_invoice.py
        images = convert_from_path(pdf_path, poppler_path=r'poppler-24.08.0\library\bin') # <--- VERIFY/UPDATE PATH
        ```
