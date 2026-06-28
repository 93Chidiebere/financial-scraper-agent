# AI Financial Scraper Agent

An intelligent, open-source AI agent designed to scrape and extract financial statement tables (Balance Sheet, Income Statement, Cash Flow) directly from the websites of listed companies.

Built using **Python**, **Playwright** (for web automation), **pdfplumber** (for table extraction), and the **Groq API** (for LLM reasoning).

---

## 🚀 Features

*   **Autonomous Web Crawling:** Navigates company websites to locate investor relations pages and download links.
*   **Robust PDF Downloading:** Combines Playwright download event handlers with a standard `urllib` fallback to handle all types of document servers.
*   **Automated Table Extraction:** Scans downloaded PDF reports for key financial headers and automatically extracts statement grids into CSV files.
*   **Think-Act-Observe Loop:** Powered by Groq's tool-calling models (e.g., `llama-3.3-70b-versatile`) to handle varied website structures dynamically.

---

## 🛠️ Setup Instructions

### 1. Clone or Copy the Project
Ensure your project files are structured as follows:
```text
financial-scraper-agent/
├── .venv/                  # Python virtual environment (ignored by git)
├── downloads/              # Downloaded financial PDFs (ignored by git)
├── extracted_data/         # Extracted financial CSVs (ignored by git)
├── .env                    # Your private Groq API key (ignored by git)
├── .env.example            # Template for environment variables
├── .gitignore              # Tells git what to ignore
├── agent.py                # Main agent orchestrator
├── browser_tool.py         # Browser & download automation tools
├── pdf_extractor_tool.py   # PDF table parser
├── README.md               # Project documentation
└── requirements.txt        # Package dependencies
```

### 2. Set Up Virtual Environment
Open PowerShell or Command Prompt in the project folder and run:
```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment (Windows PowerShell)
.venv\Scripts\Activate.ps1

# Activate virtual environment (Mac/Linux)
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

### 4. Configure Environment Variables
Create a file named `.env` in the root directory (you can copy `.env.example`):
```env
GROQ_API_KEY=your_groq_api_key_here
```
> Get a free API key from the [Groq Console](https://console.groq.com/).

---

## 📈 How to Run

Ensure your virtual environment is active, then run:

```bash
python agent.py "Extract Q1 2026 financials for MTN Nigeria starting from https://www.mtn.ng/investors/financial-reporting/"
```

The agent will:
1. Load the URL and crawl links to find the PDF.
2. Download the PDF to `downloads/`.
3. Locate pages for the Balance Sheet, Income Statement, and Cash Flow.
4. Save the parsed tables as CSVs in `extracted_data/`.
