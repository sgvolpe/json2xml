# JSON ⇄ XML Converter Dash App

A modern web app built with Dash, Dash Bootstrap Components, and Python, allowing users to:

Paste JSON or XML and automatically detect its format.

Convert between JSON and XML in real-time.

Edit either side, with bidirectional updates.

Generate random example data for testing.

Features a responsive, professional interface with auto-resizing textareas and styled containers.

---

## Features

Auto-detect JSON or XML format.

Bidirectional conversion between JSON ↔ XML.

Editable textareas with auto-resize and scroll.

Random sample generator button.

Responsive Bootstrap navbar with title and buttons.

Professional design: borders, shadows, and custom fonts.

Fully client-side CSS and JS enhancements for a modern look.


## Screenshots
![img.png](img.png)
## Installation

### 1. Clone the repository
   git clone https://github.com/yourusername/json-xml-dash.git
   cd json-xml-dash


### 2. Using Pipenv (recommended)

Linux / macOS

```bash
    pip install --user pipenv
```

Windows (PowerShell)

```powershell
    pip install pipenv
```

You can confirm installation with:

```powershell
   pipenv --version
```

Install dependencies

```bash
   pipenv install
   pipenv shell
```

### 3. Run the app

```bash
   python -m venv venv
   source venv/bin/activate  # macOS / Linux
   venv\Scripts\activate     # Windows
   pip install -r requirements.txt

```

## Usage

Paste JSON or XML in the left textarea.
Converted output appears in the right textarea.

Edit either textarea, and the other updates automatically.

Click “Generate Random Sample” to fill the textarea with sample data.

Use the navbar links and buttons for navigation or additional actions.

## Dependencies

Python ≥ 3.10

Dash

dash-bootstrap-components

xmltodict

Faker (for random data generation)



## 🔗 Useful Links

Pipenv Official Documentation
https://pipenv.pypa.io

Pipenv GitHub Repository
https://github.com/pypa/pipenv

Python Packaging User Guide (PyPA)
https://packaging.python.org/

Virtual Environments in Python
https://docs.python.org/3/tutorial/venv.html

PEP 508 – Dependency specification for Python
https://peps.python.org/pep-0508/

GIT
https://git-scm.com/install/windows

