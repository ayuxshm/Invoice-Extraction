import os
import io
import json
import openai
from google.cloud import vision
from pdf2image import convert_from_path

# 🔹 Step 1: Set Up Google Cloud Vision API Credentials
GOOGLE_CLOUD_KEY = "C:/Users/Admin/Desktop/Invoice ELIT/googlevision.json"  # Replace with your actual key file path
if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GOOGLE_CLOUD_KEY

# 🔹 Step 2: Initialize OpenAI API
OPENAI_API_KEY = ""  # Replace with your actual API key
client = openai.OpenAI(api_key=OPENAI_API_KEY)

def extract_text_from_image(image_path):
    """Extracts text from an image using Google Vision API."""
    client = vision.ImageAnnotatorClient()
    with io.open(image_path, "rb") as image_file:
        content = image_file.read()
    image = vision.Image(content=content)
    response = client.text_detection(image=image)
    texts = response.text_annotations
    return texts[0].description if texts else ""

def extract_text_from_pdf(pdf_path):
    """Converts PDF to images and extracts text using Google Vision API."""
    images = convert_from_path(pdf_path, poppler_path=r'poppler-24.08.0\library\bin')
    text = ""

    for i, image in enumerate(images):
        image_path = f"invoice_page_{i+1}.jpg"
        image.save(image_path, "JPEG")
        text += extract_text_from_image(image_path) + "\n\n"
        os.remove(image_path)  # Clean up temporary image

    return text

def extract_invoice_details(text):
    """Extract structured invoice details using OpenAI API."""
    
    prompt = f"""
    Extract the following details from the invoice and return a **valid JSON**:
    
    - Invoice Number
    - PO Number (if available)
    - Supplier Name
    - Total Amount
    - Discount (if available)
    - Tax Amount
    - VAT Amount
    - SGST 
    - CGST
    - IGST
    - Invoice Amount
    - Invoice Line Items:
      - Line Number
      - Item Code (if available)
      - Description
      - Unit of Measurement (UOM)
      - Tax Percentage
      - Quantity
      - Unit Price
      - Line Amount

    **Invoice Text:**
    {text}

    **Output must be strictly in this JSON format:**  
    ```json
    {{
      "invHeaderArr": [
        {{
          "invNumber": "<Invoice Number>",
          "poNumber": "<PO Number>",
          "supplierName": "<Supplier Name>",
          "amount": <Total Amount>,
          "discount": <Discount>,
          "taxAmount": <Tax Amount>,
          "vat": <VAT Amount>,
          "sgst": <Total SGST>,
          "cgst": <Total CGST>,
          "igst": <Total IGST>,
          "invAmount": <Invoice Amount>,
          "invLinesArr": [
            {{
              "lineNo": <Line Number>,
              "itemCode": "<Item Code>",
              "description": "<Description>",
              "uom": "<Unit of Measurement>",
              "taxPercent": <Tax Percentage>,
              "quantity": <Quantity>,
              "unitPrice": <Unit Price>,
              "lineAmount": <Line Amount>
            }}
          ]
        }}
      ]
    }}
    ```

    - **Do NOT add extra text.**
    - **Only return valid JSON.**
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4-turbo",
            messages=[
                {"role": "system", "content": "You are an expert at extracting structured data from invoices."},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )

        if not response or not response.choices:
            print("Error: Empty response from OpenAI.")
            return ""

        response_text = response.choices[0].message.content.strip()

        print("\n🔹 OpenAI Raw Response:\n", response_text)  # Debugging

        # Try parsing JSON
        try:
            invoice_json = json.loads(response_text)
            return json.dumps(invoice_json)  # Convert dict back to string
        except json.JSONDecodeError:
            print(" OpenAI returned invalid JSON, retrying with manual cleanup...")
            response_text = response_text.split("```json")[-1].split("```")[0].strip()  # Extract JSON if wrapped
            return json.dumps(json.loads(response_text))  # Convert dict back to string

    except Exception as e:
        print("OpenAI API Error:", e)
        return ""



def process_invoice(pdf_file):
    """Processes a single invoice PDF and extracts details."""
    print(f"Processing: {pdf_file}")
    extracted_text = extract_text_from_pdf(pdf_file)

    if not extracted_text.strip():
        print("Error: No text extracted from the PDF.")
        return {"error": "Failed to extract text from the invoice"}

    print("Extracted Text (First 500 chars):", extracted_text[:500])

    extracted_json = extract_invoice_details(extracted_text)

    # Ensure extracted_json is a string before calling .strip()
    if not isinstance(extracted_json, str) or not extracted_json.strip():
        print("Error: OpenAI API did not return a valid JSON response.")
        return {"error": "Failed to extract invoice details"}

    try:
        invoice_data = json.loads(extracted_json)  # Convert string to dictionary
        return invoice_data  # Return the extracted data as a dictionary
    except json.JSONDecodeError as e:
        print("Error decoding JSON response:", e)
        print("OpenAI Response:", extracted_json)  # Print for debugging
        return {"error": "Invalid JSON response from AI"}
