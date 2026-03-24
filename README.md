Automate extraction of structured data from AP/AR invoice PDFs/images and store them into Microsoft SQL Server.

Supported formats:

PDF
JPG
PNG

Extracted Data (example):

Invoice number
Date
Customer / Vendor
Job No
MBL / HBL
Currency
VAT
Total Amount
Line items (description, qty, rate, amount)

System Architecture:

                +---------------------+
                |     React UI        |
                | Upload / Review     |
                +----------+----------+
                           |
                           v
                +---------------------+
                |     .NET API        |
                |  (File Management)  |
                +----------+----------+
                           |
                           v
                +---------------------+
                | Python ML Service   |
                | OCR + Extraction    |
                +----------+----------+
                           |
                           v
                +---------------------+
                | Microsoft SQL       |
                | Invoice Database    |
                +---------------------+

Data Flow:

User Uploads Invoice
        ↓
File saved to storage
        ↓
Backend sends file to OCR service
        ↓
OCR extracts text + layout
        ↓
ML model extracts fields
        ↓
Structured JSON returned
        ↓
User verifies data in UI
        ↓
Saved into SQL database       


Folder Structure:

invoice-automation
│
├── frontend (React)
│
├── backend (ASP.NET Core)
│
├── ml-service (Python FastAPI)
│
├── database
│    └── schema.sql
│
└── docker
