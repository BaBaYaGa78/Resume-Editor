# 📄 AI Resume Generator

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-API-black.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🚀 Overview

An AI-powered resume tailoring tool that rewrites structured resume
bullet points to align with a given job description using OpenAI models.

-   Automatically rewrites resume content for better job fit\
-   Preserves structure and formatting of the original document\
-   Optimizes bullets with relevant keywords from the job description\
-   Maintains strict formatting and character limits\
-   Outputs a polished, ready-to-use Word document

------------------------------------------------------------------------

## ✨ Features

-   🔁 AI-based bullet rewriting aligned with job descriptions\
-   🧠 Keyword-aware content transformation\
-   📄 DOCX parsing and modification\
-   📏 Character limit enforcement per bullet\
-   🧾 Structured section-based processing\
-   🧹 Automatic cleanup of unused placeholders\
-   ⚙️ Fully configurable model and sections

------------------------------------------------------------------------

## 📁 Project Structure

    .
    ├── script.py
    ├── master_resume.docx
    ├── job.txt
    ├── tailored_resume.docx
    ├── .env (optional)
    └── README.md

------------------------------------------------------------------------

## ⚙️ Requirements

-   Python 3.8+
-   OpenAI Python SDK
-   python-docx

### Install dependencies

``` bash
pip install python-docx openai
```

------------------------------------------------------------------------

## 🔐 Setup

### Set OpenAI API Key

**Mac/Linux**

``` bash
export OPENAI_API_KEY=your_api_key_here
```

**Windows**

``` bash
set OPENAI_API_KEY=your_api_key_here
```

------------------------------------------------------------------------

### Configure Model

Inside `script.py`:

``` python
MODEL = "gpt-4o-mini"
```

------------------------------------------------------------------------

## 🧩 Resume Template Format

Your `master_resume.docx` must include tagged sections:

    [S1_START]
    • Bullet 1
    • Bullet 2
    [S1_END]

    [S2_START]
    • Bullet 1
    • Bullet 2
    [S2_END]

### Important Rules

-   Tags must exactly match:
    -   `[S1_START]`, `[S1_END]`
    -   `[S2_START]`, `[S2_END]`
-   Bullets must be inside markers
-   Sections must match:

``` python
SECTIONS = ["S1", "S2", "S3"]
```

------------------------------------------------------------------------

## ▶️ Usage

### 1. Add job description

Save it in:

    job.txt

### 2. Run script

``` bash
python script.py
```

### 3. Output

    tailored_resume.docx

------------------------------------------------------------------------

## 🧠 How It Works

-   Extracts bullet points from DOCX template\
-   Combines with job description\
-   Sends to OpenAI model\
-   AI rewrites bullets to match job requirements\
-   Parses structured response\
-   Replaces content in DOCX\
-   Saves updated resume

------------------------------------------------------------------------

## ⚙️ Configuration Options

### Sections

``` python
SECTIONS = ["S1", "S2", "S3"]
```

### Character Limits

``` python
enforce_length(bullets, max_chars=235)
```

### Model

``` python
MODEL = "gpt-4o-mini"
```

------------------------------------------------------------------------

## 🔒 Security

-   Store API keys in environment variables\
-   Do not hardcode secrets\
-   Add `.env` to `.gitignore`

Example `.gitignore`:

    .env
    __pycache__/
    *.pyc
    tailored_resume.docx

------------------------------------------------------------------------

## 🛠️ Customization Ideas

-   Add multiple resume templates\
-   Export to PDF\
-   Build a UI (CLI or web)\
-   Add retry logic\
-   Improve formatting preservation\
-   Batch process resumes

------------------------------------------------------------------------

## 📌 Notes

-   Requires consistent section tagging\
-   Output must follow strict format\
-   DOCX formatting is partially preserved\
-   AI output is structured and parsed automatically
