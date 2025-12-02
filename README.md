# AI-Powered Document to Excel Converter

A Python tool that reads PDF documents and converts them into structured Excel spreadsheets using AI.

## What does it do?

Takes an unstructured PDF document and extracts all the information into a clean Excel file with three columns:
- **Key**: The field name (like "Name", "Date of Birth", etc.)
- **Value**: The actual data
- **Comments**: Extra context from the document

The AI figures out what information is important and how to organize it - no manual configuration needed.

## Setup

You'll need Python installed and a Groq API key.

### Get a Groq API key

1. Go to https://console.groq.com
2. Sign up or log in
3. Create a new API key
4. Copy it somewhere safe

### Install required packages

```bash
pip install PyPDF2 groq openpyxl python-dotenv
```

### Add your API key

Create a file called `.env` in the project folder and add your key:

```
GROQ_API_KEY=your_key_here
```

Don't share this file with anyone or commit it to Git.

## How to use it

1. Put your PDF file in the `data` folder (name it `Data Input.pdf`)
2. Run the script:

```bash
python main.py
```

3. Check the `output` folder for your Excel file

That's it. The tool will process the PDF and create a structured spreadsheet automatically.

## What you'll see

When you run it, the terminal shows progress:

```
Extracting text from PDF...
Processing with AI...
Creating Excel file...
Done! Check output/Output.xlsx
```

## How it works

The script does three things:

1. **Reads the PDF** - Extracts all text from the document
2. **Sends it to AI** - Groq's LLM analyzes the text and identifies key information
3. **Makes the Excel** - Puts everything into a neat spreadsheet with proper formatting

The AI doesn't just copy-paste. It understands context, groups related information, and adds helpful notes in the Comments column.

## Important notes

- Works with any PDF that has selectable text (no image-only PDFs)
- Keeps all original information - nothing gets summarized or left out
- AI decides the best key names based on the content
- Comments explain where each piece of info came from

## Folder structure

```
project/
├── data/           # Put your input PDFs here
├── output/         # Excel files get saved here
├── main.py         # The main script
├── .env            # Your API key (don't commit this)
└── README.md       # This file
```

## Troubleshooting

**"Can't find PDF file"**  
Make sure there's a file called `Data Input.pdf` in the `data` folder.

**"API key error"**  
Check your `.env` file and make sure the key is correct.

**Excel file looks weird**  
Open it in Excel or Google Sheets - some viewers don't handle formatting well.

## Testing with other documents

Want to try it with a different PDF? Just replace the file in the `data` folder and run it again. Works with resumes, reports, forms - anything with text you can select and copy.

## Why this approach?

Traditional data extraction relies on templates and rules. This breaks when documents are formatted differently. Using an LLM means the tool adapts to whatever structure it finds in the document. It's smarter and more flexible.

## Notes

This was built as part of an internship assignment to demonstrate practical AI integration. The goal was creating something that actually solves a real problem - turning messy documents into usable data.

The code is straightforward Python. No fancy frameworks, just clean functions that do what they're supposed to do.
```
