import os
import uuid
from datetime import datetime
from PIL import Image
from werkzeug.utils import secure_filename
from flask import current_app

# ReportLab imports
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

# Safe matplotlib import to prevent report breaking
try:
    import matplotlib.pyplot as plt
    import matplotlib
    matplotlib.use('Agg')  # Use non-interactive backend
except ImportError:
    plt = None

def safe_get(obj, field, default=None):
    try:
        return getattr(obj, field) if hasattr(obj, field) else default
    except:
        return default

def allowed_file(filename, allowed_extensions=None):
    if allowed_extensions is None:
        allowed_extensions = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions

def save_uploaded_file(file, upload_folder=None, resize=None):
    if file and file.filename:
        if upload_folder is None:
            upload_folder = current_app.config['UPLOAD_FOLDER']
        
        # Create upload directory if it doesn't exist
        os.makedirs(upload_folder, exist_ok=True)
        
        # Generate unique filename
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        file_path = os.path.join(upload_folder, unique_filename)
        
        # Save file
        file.save(file_path)
        
        # Resize image if specified
        if resize and allowed_file(filename):
            try:
                with Image.open(file_path) as img:
                    img.thumbnail(resize)
                    img.save(file_path, optimize=True, quality=85)
            except Exception as e:
                print(f"Error resizing image: {e}")
        
        return unique_filename
    
    return None

def format_currency(amount):
    """Format amount as currency"""
    if amount is None:
        return "$0"
    return f"${amount:,.2f}"

def format_date(date):
    """Format date for display"""
    if date is None:
        return "N/A"
    return date.strftime("%B %d, %Y")

def get_property_stats():
    """Get property statistics for dashboard"""
    from models import Property
    
    stats = {
        'total': Property.query.count(),
        'available': Property.query.filter_by(status='Available').count(),
        'sold': Property.query.filter_by(status='Sold').count(),
        'pending': Property.query.filter_by(status='Pending').count(),
        'rented': Property.query.filter_by(status='Rented').count()
    }
    
    return stats

def get_user_stats():
    """Get user statistics for dashboard"""
    from models import User
    
    stats = {
        'total': User.query.count(),
        'admin': User.query.filter_by(role='Admin').count(),
        'agent': User.query.filter_by(role='Agent').count(),
        'seller': User.query.filter_by(role='Seller').count(),
        'buyer': User.query.filter_by(role='Buyer').count(),
        'investor': User.query.filter_by(role='Investor').count()
    }
    
    return stats

def validate_property_data(data):
    """Validate property data before saving"""
    errors = []
    
    required_fields = ['title', 'price', 'address', 'city', 'property_type']
    for field in required_fields:
        if not data.get(field):
            errors.append(f"{field.replace('_', ' ').title()} is required")
    
    if data.get('price'):
        try:
            price = float(data['price'])
            if price <= 0:
                errors.append("Price must be greater than 0")
        except ValueError:
            errors.append("Price must be a valid number")
    
    if data.get('bedrooms'):
        try:
            bedrooms = int(data['bedrooms'])
            if bedrooms < 0:
                errors.append("Bedrooms cannot be negative")
        except ValueError:
            errors.append("Bedrooms must be a valid number")
    
    if data.get('bathrooms'):
        try:
            bathrooms = float(data['bathrooms'])
            if bathrooms < 0:
                errors.append("Bathrooms cannot be negative")
        except ValueError:
            errors.append("Bathrooms must be a valid number")
    
    if data.get('area_sqft'):
        try:
            area = int(data['area_sqft'])
            if area <= 0:
                errors.append("Area must be greater than 0")
        except ValueError:
            errors.append("Area must be a valid number")
    
    return errors

def paginate_query(query, page, per_page=20):
    """Paginate a database query"""
    return query.paginate(
        page=page, 
        per_page=per_page, 
        error_out=False
    )

def send_email(to, subject, template, **kwargs):
    """Send email (placeholder for future implementation)"""
    # TODO: Implement email functionality
    print(f"Email to: {to}, Subject: {subject}")
    return True

def generate_pdf_report(data, filename):
    """Generate professional real estate PDF report using reportlab"""
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.lib import colors
    from io import BytesIO
    from datetime import datetime
    import os
    
    # Create PDF buffer
    buffer = BytesIO()
    
    # Create document
    doc = SimpleDocTemplate(filename, pagesize=letter,
                           rightMargin=72, leftMargin=72,
                           topMargin=72, bottomMargin=18)
    
    # Get styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        name='Title',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=1,  # Center
        textColor=colors.darkblue
    )
    
    heading_style = ParagraphStyle(
        name='Heading',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=12,
        textColor=colors.darkblue
    )
    
    normal_style = ParagraphStyle(
        name='Normal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=6
    )
    
    # Build document content
    story = []
    
    # HEADER
    story.append(Spacer(1, 12))
    story.append(Paragraph("URBANESTATE AI", title_style))
    story.append(Paragraph("PROPERTY INVESTMENT REPORT", title_style))
    story.append(Paragraph(f"Generated on: {datetime.now().strftime('%B %d, %Y')}", normal_style))
    story.append(Spacer(1, 20))
    
    # PROPERTY SUMMARY
    if 'property' in data:
        prop = data['property']
        story.append(Paragraph("PROPERTY SUMMARY", heading_style))
        story.append(Spacer(1, 12))
        
        location = safe_get(prop, "location") or safe_get(prop, "city", "Unknown Location")
        prop_data = [
            ['Property Title:', prop.get('title', 'N/A')],
            ['City:', prop.get('city', 'N/A')],
            ['Address:', location],
            ['Price:', f"INR {prop.get('price', 0):,}"],
            ['Property Type:', prop.get('property_type', 'N/A')],
            ['Bedrooms:', f"{prop.get('bedrooms', 0)}"],
            ['Bathrooms:', f"{prop.get('bathrooms', 0)}"],
            ['Area:', f"{prop.get('area_sqft', 0):,} sqft"]
        ]
        
        prop_table = Table(prop_data, colWidths=[2.5*inch, 3.5*inch])
        prop_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ]))
        
        story.append(prop_table)
        story.append(Spacer(1, 20))
        
        # ENHANCED PROPERTY DETAILS
        content.append(Paragraph("PROPERTY DETAILS", styles['Heading2']))
        content.append(Spacer(1, 12))
        
        # Amenities
        amenities = prop.get('amenities', 'Gym, Parking, Security')
        content.append(Paragraph(f"Amenities: {amenities}", styles['Normal']))
        content.append(Spacer(1, 6))
        
        # Locality Score
        locality_score = prop.get('locality_score', 8.2)
        content.append(Paragraph(f"Locality Score: {locality_score} / 10", styles['Normal']))
        content.append(Spacer(1, 6))
        
        # AI Insights
        ai_insight = prop.get('ai_insight', 'High investment potential area')
        content.append(Paragraph(f"AI Insight: {ai_insight}", styles['Normal']))
        content.append(Spacer(1, 12))
        
        # PROPERTY IMAGE
        if prop.get('main_image'):
            try:
                from reportlab.platypus import Image
                
                # Try to load from static/uploads first
                img_path = prop['main_image']
                if not os.path.isabs(img_path):
                    # If relative path, assume it's in static/uploads
                    img_path = os.path.join('static', img_path.lstrip('/'))
                
                if os.path.exists(img_path):
                    # Resize image to fit page width while maintaining aspect ratio
                    img = Image(img_path)
                    
                    # Calculate dimensions to fit page width (6 inches wide with margins)
                    max_width = 6 * inch
                    img_height = img.imageHeight
                    img_width = img.imageWidth
                    
                    # Calculate scaling factor
                    if img_width > max_width:
                        scale_factor = max_width / img_width
                        new_height = img_height * scale_factor
                        new_width = max_width
                    else:
                        scale_factor = max_width / img_width
                        new_height = img_height * scale_factor
                        new_width = img_width
                    
                    # Resize image
                    img.drawWidth = new_width
                    img.drawHeight = new_height
                    
                    story.append(Spacer(1, 12))
                    story.append(Paragraph("PROPERTY IMAGE", heading_style))
                    story.append(img)
                    story.append(Spacer(1, 20))
                else:
                    # Show fallback text
                    story.append(Spacer(1, 12))
                    story.append(Paragraph("PROPERTY IMAGE", heading_style))
                    story.append(Paragraph("No property image available", normal_style))
                    story.append(Spacer(1, 20))
            except Exception as e:
                print(f"Error adding image to PDF: {e}")
                # Show fallback text on error
                story.append(Spacer(1, 12))
                story.append(Paragraph("PROPERTY IMAGE", heading_style))
                story.append(Paragraph("No property image available", normal_style))
                story.append(Spacer(1, 20))
    
    # INTERIOR DESIGN SUMMARY
    if 'interior_design' in data:
        design = data['interior_design']
        story.append(Paragraph("INTERIOR DESIGN SUMMARY", heading_style))
        story.append(Spacer(1, 12))
        
        design_data = [
            ['Room Type:', design.get('room_type', 'N/A')],
            ['Design Style:', design.get('style', 'N/A')],
            ['Budget:', f"INR {design.get('budget', 0):,}"],
            ['Area:', f"{design.get('area', 0)} sqft"]
        ]
        
        design_table = Table(design_data, colWidths=[2.5*inch, 3.5*inch])
        design_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ]))
        
        story.append(design_table)
        story.append(Spacer(1, 20))
        
        # Furniture Recommendations
        if 'recommendations' in design and 'furniture' in design['recommendations']:
            furniture = design['recommendations']['furniture']
            story.append(Paragraph("FURNITURE RECOMMENDATIONS", heading_style))
            story.append(Spacer(1, 8))
            
            for item in furniture:
                story.append(Paragraph(f"• {item}", normal_style))
            story.append(Spacer(1, 12))
        
        # Color Palette
        if 'recommendations' in design and 'colors' in design['recommendations']:
            colors = design['recommendations']['colors']
            story.append(Paragraph("COLOR PALETTE", heading_style))
            story.append(Spacer(1, 8))
            
            color_text = ", ".join(colors)
            story.append(Paragraph(color_text, normal_style))
            story.append(Spacer(1, 12))
        
        # Lighting Setup
        if 'recommendations' in design and 'lighting' in design['recommendations']:
            lighting = design['recommendations']['lighting']
            story.append(Paragraph("LIGHTING SETUP", heading_style))
            story.append(Spacer(1, 8))
            
            for item in lighting:
                story.append(Paragraph(f"• {item}", normal_style))
            story.append(Spacer(1, 12))
        
        # Material Suggestions
        if 'recommendations' in design and 'materials' in design['recommendations']:
            materials = design['recommendations']['materials']
            story.append(Paragraph("MATERIAL SUGGESTIONS", heading_style))
            story.append(Spacer(1, 8))
            
            for item in materials:
                story.append(Paragraph(f"• {item}", normal_style))
            story.append(Spacer(1, 12))
        
        # Estimated Interior Cost
        if 'recommendations' in design and 'budget_range' in design['recommendations']:
            cost_range = design['recommendations']['budget_range']
            story.append(Paragraph("ESTIMATED INTERIOR COST", heading_style))
            story.append(Spacer(1, 8))
            story.append(Paragraph(cost_range, normal_style))
            story.append(Spacer(1, 20))
    
    # INTERIOR DESIGN PLAN
    if 'interior_design' in data:
        story.append(Paragraph("INTERIOR DESIGN PLAN", heading_style))
        story.append(Spacer(1, 12))
        
        # Display all interior design information as bullet lists
        design = data['interior_design']
        
        # Room Type and Style
        story.append(Paragraph(f"Room: {design.get('room_type', 'N/A')} | Style: {design.get('style', 'N/A')}", normal_style))
        story.append(Spacer(1, 8))
        
        # Furniture Recommendations
        if 'recommendations' in design and 'furniture' in design['recommendations']:
            furniture = design['recommendations']['furniture']
            story.append(Paragraph("FURNITURE RECOMMENDATIONS", heading_style))
            story.append(Spacer(1, 8))
            
            for item in furniture:
                story.append(Paragraph(f"• {item}", normal_style))
            story.append(Spacer(1, 12))
        
        # Color Palette
        if 'recommendations' in design and 'colors' in design['recommendations']:
            colors = design['recommendations']['colors']
            story.append(Paragraph("COLOR PALETTE", heading_style))
            story.append(Spacer(1, 8))
            
            color_text = ", ".join(colors)
            story.append(Paragraph(color_text, normal_style))
            story.append(Spacer(1, 12))
        
        # Lighting Setup
        if 'recommendations' in design and 'lighting' in design['recommendations']:
            lighting = design['recommendations']['lighting']
            story.append(Paragraph("LIGHTING SETUP", heading_style))
            story.append(Spacer(1, 8))
            
            for item in lighting:
                story.append(Paragraph(f"• {item}", normal_style))
            story.append(Spacer(1, 12))
        
        # Material Suggestions
        if 'recommendations' in design and 'materials' in design['recommendations']:
            materials = design['recommendations']['materials']
            story.append(Paragraph("MATERIAL SUGGESTIONS", heading_style))
            story.append(Spacer(1, 8))
            
            for item in materials:
                story.append(Paragraph(f"• {item}", normal_style))
            story.append(Spacer(1, 12))
        
        # Estimated Interior Cost
        if 'recommendations' in design and 'budget_range' in design['recommendations']:
            cost_range = design['recommendations']['budget_range']
            story.append(Paragraph("ESTIMATED INTERIOR COST", heading_style))
            story.append(Spacer(1, 8))
            story.append(Paragraph(cost_range, normal_style))
            story.append(Spacer(1, 20))
    else:
        # No interior design plan
        story.append(Spacer(1, 20))
        story.append(Paragraph("INTERIOR DESIGN PLAN", heading_style))
        story.append(Spacer(1, 12))
        story.append(Paragraph("No interior design plan generated for this property", normal_style))
        story.append(Spacer(1, 20))
    
    # DEVELOPMENT FEASIBILITY ANALYSIS
    if 'development' in data:
        dev = data['development']
        story.append(Paragraph("DEVELOPMENT FEASIBILITY ANALYSIS", heading_style))
        story.append(Spacer(1, 12))
        
        # Convert Decimal values to float for formatting with safe defaults
        total_build_area = float(dev.get('total_build_area', 0)) if dev.get('total_build_area') is not None else 0.0
        construction_cost = float(dev.get('construction_cost', 0)) if dev.get('construction_cost') is not None else 0.0
        sale_value = float(dev.get('sale_value', 0)) if dev.get('sale_value') is not None else 0.0
        profit = float(dev.get('profit', 0)) if dev.get('profit') is not None else 0.0
        roi = float(dev.get('roi', 0)) if dev.get('roi') is not None else 0.0
        
        # Ensure all values are float for calculations
        total_build_area_float = float(total_build_area)
        construction_cost_float = float(construction_cost)
        sale_value_float = float(sale_value)
        profit_float = float(profit)
        roi_float = float(roi)
        
        dev_data = [
            ['Total Buildable Area:', f"{total_build_area_float:,.2f} sqft" if total_build_area_float > 0 else 'N/A'],
            ['Estimated Floors:', f"{dev.get('floors_possible', 0)}"],
            ['Estimated Units:', f"{dev.get('estimated_units', 0)}"],
            ['Construction Cost:', f"INR {construction_cost_float:,.2f}" if construction_cost_float > 0 else 'N/A'],
            ['Estimated Sale Value:', f"INR {sale_value_float:,.2f}" if sale_value_float > 0 else 'N/A'],
            ['Profit:', f"INR {profit_float:,.2f}" if profit_float > 0 else 'N/A'],
            ['ROI:', f"{roi_float:.2f}%" if roi_float > 0 else 'N/A'],
            ['Project Risk Rating:', dev.get('risk_rating', 'N/A')]
        ]
        
        dev_table = Table(dev_data, colWidths=[2.5*inch, 3.5*inch])
        dev_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ]))
        
        story.append(dev_table)
        story.append(Spacer(1, 20))
    else:
        # No development analysis
        story.append(Spacer(1, 20))
        story.append(Paragraph("DEVELOPMENT FEASIBILITY ANALYSIS", heading_style))
        story.append(Spacer(1, 12))
        story.append(Paragraph("No development feasibility analysis available", normal_style))
        story.append(Spacer(1, 20))
    
    # FOOTER
    story.append(PageBreak())
    story.append(Spacer(1, 30))
    story.append(Paragraph("Generated by UrbanEstate AI", normal_style))
    story.append(Paragraph(f"Report generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", normal_style))
    
    # Build PDF
    doc.build(story)
    
    # Save to buffer
    pdf_value = buffer.getvalue()
    buffer.close()
    
    return pdf_value

# ================= SAFE PDF FUNCTIONS =================

from reportlab.platypus import Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf_report(data):
    return b""

def generate_module_report(data):
    return b""

def generate_comprehensive_report(report_data, report_title):
    styles = getSampleStyleSheet()
    story = []

    if not report_data:
        report_data = {}

    property = report_data.get('property')

    story.append(Paragraph("INVESTMENT REPORT", styles['Title']))
    story.append(Spacer(1, 12))

    if property:
        story.append(Paragraph(f"Property: {getattr(property, 'title', 'N/A')}", styles['Normal']))
        story.append(Paragraph(f"Price: {getattr(property, 'price', 'N/A')}", styles['Normal']))
        story.append(Spacer(1, 12))

    if report_data.get('interior'):
        story.append(Paragraph("INTERIOR DESIGN PLAN", styles['Heading2']))
        story.append(Paragraph(str(report_data.get('interior')), styles['Normal']))
        story.append(Spacer(1, 10))

    if report_data.get('development'):
        story.append(Paragraph("DEVELOPMENT FEASIBILITY ANALYSIS", styles['Heading2']))
        story.append(Paragraph(str(report_data.get('development')), styles['Normal']))
        story.append(Spacer(1, 10))

    if report_data.get('finance'):
        story.append(Paragraph("FINANCE ADVISOR ANALYSIS", styles['Heading2']))
        story.append(Paragraph(str(report_data.get('finance')), styles['Normal']))
        story.append(Spacer(1, 10))

    if report_data.get('comparison'):
        story.append(Paragraph("PROPERTY COMPARISON", styles['Heading2']))
        story.append(Paragraph(str(report_data.get('comparison')), styles['Normal']))
        story.append(Spacer(1, 10))

    return story

# =====================================================

def calculate_financials(property):
    """Unified finance calculation function"""
    price = property.price or 5000000

    emi = price * 0.008
    rent_yield = (price * 0.03) / 12
    roi = 8.5
    tax = price * 0.07

    return {
        'emi': emi,
        'rent_yield': rent_yield,
        'roi': roi,
        'tax': tax
    }
