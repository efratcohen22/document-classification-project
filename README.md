# document-classification-project
Automated document classification system that analyzes text content and categorizes documents by sensitivity level (S# Document Classification System

A Python-based tool for automatically classifying documents into sensitivity levels: **Sensitive**, **Internal**, and **Public**.

## Overview

This project demonstrates practical data classification skills by implementing an automated system that:
- Analyzes document content using keyword matching
- Classifies documents into appropriate sensitivity levels
- Generates detailed reports and visualizations
- Supports multiple file formats (PDF, Word, Text)

## Classification Logic

**Sensitive Documents:**
- Contains personal data, financial information, passwords, or confidential material
- Keywords: "social security", "credit card", "confidential", "classified", etc.

**Internal Documents:**  
- Company-related content meant for internal use
- Keywords: "internal", "employee", "meeting", "project", "budget", etc.

**Public Documents:**
- Information suitable for public consumption
- Keywords: "public", "press release", "marketing", "announcement", etc.

**Default:** Documents without specific keywords are classified as "Internal" for safety.

## Features

- **Multi-format support:** PDF, Word (.docx), and text files
- **Keyword-based classification:** Uses predefined keyword lists for accuracy
- **Detailed reporting:** CSV output with classification reasoning
- **Visual analytics:** Pie charts and bar graphs of results
- **Extensible design:** Easy to modify keywords or add new classification levels

## Technical Implementation

- **Text Extraction:** PyPDF2 for PDFs, python-docx for Word documents
- **Data Processing:** Pandas for result management and analysis  
- **Visualization:** Matplotlib for generating charts and reports
- **Classification Algorithm:** Keyword frequency analysis with confidence scoring

## Sample Output

```
Classification Summary:
Total documents processed: 25
Internal: 12 documents (48.0%)
Public: 8 documents (32.0%)
Sensitive: 5 documents (20.0%)
```

## Use Cases

This tool can be applied to:
- Information security audits
- Data governance compliance
- Document management systems
- Privacy impact assessments
- Regulatory compliance (GDPR, HIPAA, etc.)

## Skills Demonstrated

- **Data Classification:** Practical implementation of information sensitivity levels
- **Python Programming:** Object-oriented design, file processing, data analysis
- **Information Security:** Understanding of data sensitivity and classification standards
- **Data Visualization:** Creating meaningful charts and reports from analysis results
- **Documentation:** Clear project structure and user instructions

## Future Enhancements

- Machine learning integration for improved accuracy
- Support for additional file formats (Excel, PowerPoint)
- Web-based interface for easier use
- Integration with cloud storage platforms
- Advanced natural language processing for context analysis

---

*This project was created to demonstrate practical data classification skills for cybersecurity and data governance applications.*ensitive/Internal/Public). Built with Python, featuring keyword-based classification, CSV reporting, and data visualization.
