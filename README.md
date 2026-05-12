# Namrita's AI Testcase Generator

**Version:** 1.0.0

## Description

Namrita's AI Testcase Generator is an intelligent, Streamlit-based web application designed to accelerate the QA process. By leveraging the Groq API (Llama 3.3 70B Versatile model), this tool automatically generates comprehensive API and functional test cases from manual text requirements or uploaded PDF documents.

In addition to generating manual test cases, the application accelerates test automation by translating the generated test cases directly into ready-to-use **Playwright (TypeScript)** and **Selenium (Java)** automation scripts.

## Key Features

- **Requirement Ingestion:** Type requirements manually or upload a PDF to automatically extract the text.
- **Test Case Generation:** Automatically generates Functional, Negative, and Edge test cases in a structured format.
- **Export Capabilities:** Download the generated manual test cases instantly as an Excel (`.xlsx`) file.
- **Playwright Automation:** Generates Playwright TypeScript automation scripts complete with assertions and best practices.
- **Selenium Automation:** Generates Selenium Java automation scripts for enterprise-grade testing.

## Technology Stack

- **Language:** Python 3.8+
- **Framework:** Streamlit
- **AI / LLM:** Groq API (llama-3.3-70b-versatile)
- **Data Processing:** Pandas, PyPDF, OpenPyXL

## Getting Started

### 1. Install Dependencies

The project dependencies are managed via `pyproject.toml`. To install them, run:

```bash
pip install .
```

_(Alternatively, install manually: `pip install streamlit groq pandas pypdf openpyxl`)_

### 2. Setup API Keys

This application requires a Groq API key to function.
Create a `.streamlit/secrets.toml` file in the root directory and add your key:

```toml
# .streamlit/secrets.toml
GROQ_API_KEY = "your_groq_api_key_here"
```

### 3. Run the Application

Launch the Streamlit app locally by running:

```bash
streamlit run pdf_loader.py
```

## Usage Workflow

1. Enter your API/functional requirements in the text box or upload a PDF.
2. Click **Generate test cases** to create and view the manual test cases (downloadable as Excel).
3. Once generated, click **Generate Playwright testcases** or **Generate Selenium testcases** to generate automation code based on the generated scenarios.
4. Download the generated `.ts` or `.java` scripts directly from the UI.

## Version History

### 1.0.0

- Initial release
