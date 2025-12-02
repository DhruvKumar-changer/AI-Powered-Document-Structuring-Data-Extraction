import PyPDF2
from groq import Groq
import openpyxl
from openpyxl.styles import Font, Alignment
import os
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

def extract_text_from_pdf(pdf_path):
    """Extract all text from PDF file"""
    print("📄 Extracting text from PDF...")
    
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
    
    print(f" Extracted {len(text)} characters from PDF\n")
    return text

def extract_structured_data_with_llm(pdf_text):
    """Use LLM to extract key-value pairs with comments"""
    print(" Processing text with LLM...")
    
    prompt = f"""
You are an expert data extraction assistant. Analyze the following document and extract ALL information as key-value pairs.

CRITICAL REQUIREMENTS:
1. Extract 100% of the content - nothing should be missed
2. Create logical key names (e.g., "Full Name", "Date of Birth", "Current Organization")
3. For each key-value pair, add a "Comments" field with additional context from the document
4. Preserve original language and exact wording from the document
5. Do NOT summarize or paraphrase - keep exact details
6. Organize data logically: Personal Info → Career → Education → Certifications → Skills

OUTPUT FORMAT (JSON):
{{
  "data": [
    {{
      "key": "Key name",
      "value": "Exact value from document",
      "comments": "Additional context or related information from document"
    }}
  ]
}}

DOCUMENT TEXT:
{pdf_text}

Extract everything systematically. Return valid JSON only.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a precise data extraction expert. Always return valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0,
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        print(f" LLM extracted {len(result['data'])} key-value pairs\n")
        return result['data']
    
    except Exception as e:
        print(f" Error with LLM: {e}")
        return None

def create_excel_output(data, output_path):
    """Create structured Excel file"""
    print(" Creating Excel output...")
    
    # Create workbook and sheet
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Extracted Data"
    
    # Add headers
    headers = ["#", "Key", "Value", "Comments"]
    ws.append(headers)
    
    # Style headers
    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal='left', vertical='top', wrap_text=True)
    
    # Add data rows
    for idx, item in enumerate(data, start=1):
        ws.append([
            idx,
            item.get('key', ''),
            item.get('value', ''),
            item.get('comments', '')
        ])
    
    # Adjust column widths
    ws.column_dimensions['A'].width = 5
    ws.column_dimensions['B'].width = 30
    ws.column_dimensions['C'].width = 35
    ws.column_dimensions['D'].width = 80
    
    # Apply text wrapping to all cells
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
        for cell in row:
            cell.alignment = Alignment(vertical='top', wrap_text=True)
    
    # Save file
    wb.save(output_path)
    print(f" Excel file created: {output_path}\n")

def main():
    """Main execution function"""
    print("=" * 60)
    print(" AI-Powered Document Structuring & Data Extraction")
    print("=" * 60 + "\n")
    
    # File paths
    pdf_path = "data/Data Input.pdf"
    output_path = "output/Output.xlsx"
    
    # Check if PDF exists
    if not os.path.exists(pdf_path):
        print(f" Error: {pdf_path} not found!")
        return
    
    # Create output directory
    os.makedirs("output", exist_ok=True)
    
    # Step 1: Extract text from PDF
    pdf_text = extract_text_from_pdf(pdf_path)
    
    # Step 2: Process with LLM
    structured_data = extract_structured_data_with_llm(pdf_text)
    
    if not structured_data:
        print("Failed to extract data. Please check your API key and try again.")
        return
    
    # Step 3: Create Excel output
    create_excel_output(structured_data, output_path)
    
    print("=" * 60)
    print(" SUCCESS! Assignment completed.")
    print(f" Output saved to: {output_path}")
    print("=" * 60)

if __name__ == "__main__":
    main()