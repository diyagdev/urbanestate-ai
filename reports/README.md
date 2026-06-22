# Reports Directory

This directory contains PDF report generation functionality for UrbanEstate AI.

## Structure

```
reports/
├── __init__.py
├── pdf_generator.py
├── property_reports.py
├── market_reports.py
├── user_reports.py
├── templates/
│   ├── property_report.html
│   ├── market_analysis.html
│   └── user_activity.html
├── styles/
│   └── report_styles.css
└── requirements.txt
```

## Report Types

### 1. Property Reports
- **File**: `property_reports.py`
- **Purpose**: Generate detailed property reports
- **Features**: Property details, images, market analysis, price estimates

### 2. Market Reports
- **File**: `market_reports.py`
- **Purpose**: Generate market analysis reports
- **Features**: Market trends, price comparisons, investment insights

### 3. User Activity Reports
- **File**: `user_reports.py`
- **Purpose**: Generate user activity and performance reports
- **Features**: User statistics, property views, inquiry history

## PDF Generation

Using ReportLab for PDF generation:

```python
from reports.pdf_generator import PDFGenerator
from reports.property_reports import PropertyReport

# Generate property report
generator = PDFGenerator()
report = PropertyReport(property_id)
pdf_content = generator.generate_report(report)

# Save or serve PDF
generator.save_pdf(pdf_content, 'property_report.pdf')
```

## Report Templates

HTML templates for report styling:
- Jinja2 templating
- Bootstrap CSS for styling
- Chart.js for data visualization

## Automation

Scheduled report generation:
- Daily market reports
- Weekly property summaries
- Monthly user analytics

## Email Integration

Automatic email delivery of reports:
- SMTP configuration
- Attachment handling
- Scheduled delivery

## Features

- Customizable report templates
- Automated generation
- Email delivery
- Interactive charts
- Mobile-friendly layout
