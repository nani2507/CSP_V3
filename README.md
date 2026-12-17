# Voice-Based AI-Assisted Police Complaint Drafting System

An AI-powered web application designed to assist police personnel in preparing structured police complaint drafts from citizens' voice narrations in **Telugu and English**.

## Overview

The Voice-Based AI-Assisted Police Complaint Drafting System aims to simplify the traditional police complaint documentation process using Artificial Intelligence, Speech Recognition and Web Technologies.

Police personnel can record a complainant's voice directly through the application or upload an existing audio recording. The system converts the speech into text and processes the transcribed narration using an AI model to generate a formally structured police complaint.

The generated draft can be reviewed, edited and modified by police personnel before being finalised. The application also supports PDF generation and digital complaint record management.

The system is designed as an assistive tool. Verification, modification and final approval remain the responsibility of authorised police personnel.

## Key Features

- **Voice Recording:** Record a complainant's narration directly through the application.
- **Audio Upload:** Upload existing audio recordings for processing.
- **Speech Recognition:** Convert spoken narration into text.
- **AI-Assisted Complaint Drafting:** Analyse the transcribed narration and generate structured complaint drafts.
- **Bilingual Complaint Generation:** Generate complaint drafts in Telugu and English.
- **PDF Generation:** Generate printable complaint documents.
- **Dashboard:** View and manage complaint records.
- **Digital Record Management:** Store complaint records for future reference.
- **Complaint History and Search:** Access and retrieve previously stored complaints.
- **Location Settings:** Configure station-related document settings.

## System Workflow

1. The complainant provides a voice narration.
2. The Speech Recognition module converts the audio into text.
3. The AI Complaint Drafting Engine analyses the transcribed narration.
4. The system generates a structured complaint in Telugu or English.
5. Police personnel review and modify the generated draft if required.
6. The final complaint is converted into a PDF document.
7. Complaint records are stored digitally for future access and retrieval.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| AI Integration | Groq API |
| Speech Processing | Speech Recognition |
| Document Generation | PDF Generation |
| Interface | Web Application |

## Project Structure

```text
CSP_V3/
│
├── app.py
├── ai_generator.py
├── speech.py
├── database.py
├── pdf_generator.py
├── station_config.json
├── req.txt
│
├── fonts/
│   └── TiroTelugu-Regular.ttf
│
└── templates/
    ├── dashboard.html
    ├── english.html
    ├── error.html
    ├── record.html
    ├── result.html
    └── settings.html
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nani2507/CSP_V3.git
cd CSP_V3
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r req.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Use your own API key. Never commit the `.env` file to GitHub.

### 5. Run the application

```bash
python app.py
```

Open the local URL displayed in your terminal to access the application.

## Important Note

This application is intended to assist police personnel with complaint documentation. AI-generated complaint drafts must be reviewed and verified by authorised personnel before official use.

Do not upload real complaint records, citizen information, audio recordings or confidential police documents to this public repository.

## Project Information

**Project:** Community Service Project (CSP)

**Title:** Voice-Based AI-Assisted Police Complaint Drafting System

**Domain:** Artificial Intelligence, Speech Recognition and Web Development

**Repository:** [CSP_V3](https://github.com/nani2507/CSP_V3)

---

*Developed as an application of Artificial Intelligence in public service documentation, with an emphasis on human supervision and responsible AI-assisted workflows.*
