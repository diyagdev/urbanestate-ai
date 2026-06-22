from flask import Blueprint, render_template, request, redirect, url_for, session, flash, jsonify, current_app, send_file
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from models import db, User, Property, Favorite, LocalityInsight, Facility, Locality, Inquiry, PropertyImage, Report, Feedback, Contact, BlogPost
from functools import wraps
from datetime import datetime, timedelta
from analytics_engine import growth_score, rental_yield, investment_rating, forecast_price
from auth import login_required, role_required
from utils import generate_pdf_report, generate_module_report
import os
import sqlalchemy as sa

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def home():
    # Redirect logged-in users to dashboard
    if session.get('user_id'):
        return redirect(url_for('main.dashboard'))
    
    featured_properties = Property.query.filter_by(status='Available').limit(6).all()
    feedback_list = Feedback.query.order_by(Feedback.created_at.desc()).limit(3).all()
    return render_template('home.html', featured_properties=featured_properties, feedback_list=feedback_list)

@main_bp.route('/about')
def about():
    return render_template('about.html')

@main_bp.route('/features')
def features():
    return render_template('features.html')

@main_bp.route('/faq')
def faq():
    return render_template('faq.html')

# Role-specific dashboard routes
@main_bp.route('/dashboard/admin')
@login_required
def admin_dashboard():
    user_id = session.get('user_id')
    
    if not user_id:
        return redirect(url_for("auth.login"))
    
    user = User.query.get(user_id)
    
    if not user:
        return redirect(url_for("auth.login"))
    
    try:
        total_inquiries = Inquiry.query.count()
    except:
        total_inquiries = 0
    
    # Feedback data
    feedback_count = Feedback.query.count()
    recent_feedback = Feedback.query.order_by(Feedback.created_at.desc()).limit(5).all()
    
    # Contact data
    contact_count = Contact.query.count()
    recent_contacts = Contact.query.order_by(Contact.created_at.desc()).limit(5).all()
    
    # Chart data for last 7 days
    from datetime import datetime, timedelta
    last_7_days = [(datetime.utcnow() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(6, -1, -1)]
    
    user_counts = [User.query.filter(User.created_at <= day).count() for day in last_7_days]
    property_counts = [Property.query.filter(Property.created_at <= day).count() for day in last_7_days]
    inquiry_counts = [Inquiry.query.filter(Inquiry.created_at <= day).count() for day in last_7_days]
    
    # Total properties for conversion rate calculation
    total_properties = Property.query.count()
    
    # System health metrics
    active_listings = Property.query.filter_by(status='Available').count()
    pending_deals = Property.query.filter_by(status='Pending').count()
    closed_deals = Property.query.filter_by(status='Sold').count()
    conversion_rate = (closed_deals / total_properties * 100) if total_properties > 0 else 0
    
    # Global Analytics Engine Integration
    analytics = {
        "investment_rating": investment_rating(),
        "rental_yield": rental_yield(),
        "growth": growth_score(10)
    }
    
    context = {
        'user': user,
        'user_role': user.role,
        'total_users': User.query.count(),
        'total_properties': total_properties,
        'total_inquiries': total_inquiries,
        'feedback_count': feedback_count,
        'recent_feedback': recent_feedback,
        'contact_count': contact_count,
        'recent_contacts': recent_contacts,
        'recent_users': User.query.order_by(User.created_at.desc()).limit(5).all(),
        'recent_properties': Property.query.order_by(Property.created_at.desc()).limit(5).all(),
        'analytics': analytics,
        'chart_labels': last_7_days,
        'user_counts': user_counts,
        'property_counts': property_counts,
        'inquiry_counts': inquiry_counts,
        'active_listings': active_listings,
        'pending_deals': pending_deals,
        'closed_deals': closed_deals,
        'conversion_rate': round(conversion_rate, 1)
    }
    return render_template('dashboard/admin.html', **context)

@main_bp.route('/analytics')
@login_required
def analytics_dashboard():

    properties = Property.query.all()

    city_count = {}
    bhk_count = {}
    locality_count = {}
    type_count = {}

    price_data = []
    risk_data = []

    city_prices = {}
    locality_scores = {}
    rental_yield = {}

    for p in properties:

        # Existing analytics
        city_count[p.city] = city_count.get(p.city,0) + 1
        bhk_count[p.bhk] = bhk_count.get(p.bhk,0) + 1
        locality_count[p.locality] = locality_count.get(p.locality,0) + 1
        type_count[p.property_type] = type_count.get(p.property_type,0) + 1

        price_data.append(float(p.price))

        risk = 10 - min(float(p.price) / 10000000, 9)
        risk_data.append(risk)

        # City average price
        city_prices.setdefault(p.city, []).append(float(p.price))

        # Locality investment score
        locality_scores[p.locality] = locality_scores.get(p.locality,0) + float(p.price)

        # Rental yield estimate
        if p.price > 0:
            rental_yield[p.city] = rental_yield.get(p.city,0) + (float(p.price) * 0.03)

    avg_city_prices = {c: sum(v)/len(v) for c,v in city_prices.items()}

    return render_template(
        "analytics/dashboard.html",
        city_data=city_count,
        bhk_data=bhk_count,
        locality_data=locality_count,
        type_data=type_count,
        price_data=price_data,
        risk_data=risk_data,
        city_price_data=avg_city_prices,
        locality_score_data=locality_scores,
        rental_yield_data=rental_yield
    )

@main_bp.route('/dashboard/buyer')
@login_required
def buyer_dashboard():
    from models import User
    from decimal import Decimal
    
    user_id = session.get('user_id')
    
    if not user_id:
        return redirect(url_for("auth.login"))
    
    user = User.query.get(user_id)
    
    if not user:
        return redirect(url_for("auth.login"))
    
    if getattr(user, "role", None) != 'Buyer':
        return redirect('/')
    
    # Get buyer's inquiries and preferences
    my_inquiries = Inquiry.query.filter_by(user_id=user.id).all()
    
    # Get saved properties (ensure variable is defined)
    saved_properties = []
    try:
        if hasattr(Favorite, 'user_id'):
            saved_properties = Favorite.query.filter_by(user_id=user.id).all()
    except:
        pass
    saved_properties_count = len(saved_properties) if saved_properties else 0
    
    # AI Recommendations Logic
    # Get user's viewed/inquired property types and cities
    user_property_types = []
    user_cities = []
    user_price_range = []
    
    for inquiry in my_inquiries:
        if inquiry.property:
            user_property_types.append(inquiry.property.property_type)
            user_cities.append(inquiry.property.city)
            user_price_range.append(Decimal(str(inquiry.property.price)) if inquiry.property.price else Decimal("0"))
    
    # Get most common preferences
    preferred_type = max(set(user_property_types), key=user_property_types.count) if user_property_types else 'Apartment'
    preferred_city = max(set(user_cities), key=user_cities.count) if user_cities else 'Nagpur'
    
    # FIX avg_price CALCULATION - CORRECT WAY
    prices = [Decimal(str(p)) for p in user_price_range if p]
    avg_price = (sum(prices) / Decimal(len(str(len(prices))))) if prices else Decimal("5000000")
    
    # FORCE DECIMAL ON FETCH - REMOVE ALL FLOAT USAGE
    avg_price = Decimal(str(avg_price)) if avg_price else Decimal("0")
    
    # Smart Metrics Calculation
    # Avg Price in Selected City
    city_properties = Property.query.filter_by(city=preferred_city, status='Available').all()
    city_prices = [Decimal(str(p.price)) if p.price else Decimal("0") for p in city_properties]
    avg_city_price = Decimal(str(sum(city_prices) / len(city_prices))) if city_properties else Decimal("5000000")
    
    # Budget Match % (using Decimal for financial calculations)
    budget_match = min(95, max(70, int((avg_price / avg_city_price) * 100))) if avg_city_price > 0 else 85
    
    # Recommended Score (based on user activity)
    inquiries_count = len(my_inquiries) if my_inquiries else 0
    activity_score = min(95, max(70, inquiries_count * 5 + saved_properties_count * 3))
    
    # Saved vs Viewed ratio
    viewed_properties = len(set([inquiry.property_id for inquiry in my_inquiries if inquiry.property_id]))
    saved_viewed_ratio = int((saved_properties_count / viewed_properties) * 100) if viewed_properties > 0 else 0
    
    # Get recommended properties based on preferences
    recommended_properties = Property.query.filter(
        Property.status == 'Available',
        Property.property_type == preferred_type,
        Property.city == preferred_city,
        Property.price <= avg_price * Decimal("1.2")  # 20% above average
    ).limit(6).all()
    
    # STEP 1: ENSURE MINIMUM 6 PROPERTIES
    if len(recommended_properties) < 6:
        additional = Property.query.filter_by(status='Available').limit(6 - len(recommended_properties)).all()
        recommended_properties = list(recommended_properties) + additional
    
    # STEP 2: CREATE SECTIONS
    featured_properties = recommended_properties[:3]
    recommended_properties = recommended_properties[3:6]
    
    # Add AI Match Score to each property
    import random
    for property in featured_properties + recommended_properties:
        # Simple AI scoring logic
        property_price = Decimal(str(property.price)) if property.price else Decimal("0")
        budget_score = 100 - abs((property_price - avg_price) / avg_price * 100) if avg_price > 0 else 85
        location_score = 100 if property.city == preferred_city else 75
        type_score = 100 if property.property_type == preferred_type else 80
        
        # Calculate match score (70-95 range)
        property.match_score = min(95, max(70, int((budget_score + location_score + type_score) / 3)))
        
        # Add boolean flag for template (STEP 2: MOVE LOGIC TO BACKEND)
        property.is_good_deal = property_price <= avg_price * Decimal("1.1")
        
        # STEP 1: BACKEND LOGIC - AI-driven deal intelligence badges
        if property_price <= avg_price * Decimal("0.9"):
            property.deal_tag = "🔥 Hot Deal"
        elif property_price <= avg_price:
            property.deal_tag = "✅ Fair Price"
        else:
            property.deal_tag = "💎 Premium"
    
    # Fallback to latest properties if no recommendations
    if not recommended_properties:
        recommended_properties = Property.query.filter_by(status='Available').order_by(Property.created_at.desc()).limit(6).all()
        # Add match scores to fallback properties
        for property in recommended_properties:
            property.match_score = random.randint(75, 90)
            property.is_good_deal = True  # Default fallback properties as good deals
    
    # Get trending properties (most viewed/inquired)
    trending_properties = Property.query.join(Inquiry).filter(
        Property.status == 'Available'
    ).group_by(Property.id).order_by(db.func.count(Inquiry.id).desc()).limit(4).all()
    
    # Buyer Analytics
    saved_properties_count = Favorite.query.filter_by(user_id=user.id).count() if hasattr(Favorite, 'user_id') else 0
    inquiries_count = len(my_inquiries) if my_inquiries else 0
    preferred_type_display = preferred_type
    
    # Calculate budget range using Decimal
    budget_low = int(avg_price * Decimal("0.8"))
    budget_high = int(avg_price * Decimal("1.2"))
    budget_range = f"₹{budget_low:,} - ₹{budget_high:,}" if avg_price else "Flexible"
    
    # Ensure avg_price is defined for template (STEP 3: ENSURE avg_price EXISTS)
    avg_price = avg_price if 'avg_price' in locals() else Decimal("0")
    
    # Chart data for buyer dashboard (STEP 1: ENSURE price_trends and months are Python lists)
    price_trends = [45, 48, 52, 49, 55, 58]
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    
    # Actionable Insights Data
    best_locality = "Civil Lines" if preferred_city == "Nagpur" else "Koregaon Park"
    trending_type = "2BHK Apartment" if preferred_type == "Apartment" else "3BHK Villa"
    avg_roi = "12.5%"
    market_status = "Bullish" if inquiries_count > 5 else "Stable"
    
    # AI Insights - Behavior Based
    ai_insights = []
    
    if inquiries_count > 0:
        ai_insights.append(f"You are actively exploring {preferred_type}s in {preferred_city}")
    
    if saved_properties_count > 0:
        if avg_price < Decimal("4000000"):
            ai_insights.append("You prefer budget-friendly properties under ₹40L")
        elif avg_price < Decimal("8000000"):
            ai_insights.append("You prefer mid-range properties between ₹40L-₹80L")
        else:
            ai_insights.append("You prefer premium properties above ₹80L")
    
    if saved_viewed_ratio > 50:
        ai_insights.append(f"High engagement: {saved_viewed_ratio}% of viewed properties saved")
    elif saved_viewed_ratio > 20:
        ai_insights.append(f"Good engagement: {saved_viewed_ratio}% of viewed properties saved")
    else:
        ai_insights.append(f"Consider saving more properties: currently {saved_viewed_ratio}% saved")
    
    # Add general insights
    ai_insights.append(f"{preferred_type}s in {preferred_city} are trending this month")
    ai_insights.append(f"Your budget matches {budget_match}% of market rates")
    
    context = {
        'user': user,
        'user_role': user.role,
        'my_inquiries': my_inquiries,
        'saved_properties_count': saved_properties_count,
        'recommended_properties': recommended_properties,
        'trending_properties': trending_properties,
        'inquiries_count': inquiries_count,
        'preferred_type': preferred_type_display,
        'budget_range': budget_range,
        'ai_insights': ai_insights,
        'preferred_city': preferred_city,
        # Smart Metrics
        'avg_city_price': avg_city_price,
        'budget_match': budget_match,
        'activity_score': activity_score,
        'saved_viewed_ratio': saved_viewed_ratio,
        # Ensure avg_price is available to template
        'avg_price': avg_price
    }
    
    # Add chart data to context (STEP 1: ENSURE price_trends and months are passed)
    context.update({
        "price_trends": price_trends,
        "months": months,
        # STEP 3: PASS TO TEMPLATE
        "featured_properties": featured_properties,
        "recommended_properties": recommended_properties,
        # Actionable Insights Data
        "best_locality": best_locality,
        "trending_type": trending_type,
        "avg_roi": avg_roi,
        "market_status": market_status
    })
    return render_template('dashboard/buyer.html', **context)

@main_bp.route('/buyer/inquiries')
@login_required
def buyer_inquiries():
    """Buyer inquiries page"""
    user_id = session.get('user_id')
    
    if not user_id:
        return redirect(url_for("auth.login"))
    
    user = User.query.get(user_id)
    
    if not user:
        return redirect(url_for("auth.login"))
    
    if getattr(user, "role", None) != 'Buyer':
        return redirect('/')
    
    inquiries = Inquiry.query.filter_by(
        user_id=user.id
    ).order_by(Inquiry.created_at.desc()).all()
    
    return render_template(
        'dashboard/buyer_inquiries.html',
        inquiries=inquiries or []
    )

@main_bp.route('/dashboard/seller')
@login_required
def seller_dashboard():
    
    user_id = session.get("user_id")
    
    if not user_id:
        return redirect(url_for("auth.login"))
    
    user = User.query.get(user_id)
    
    if not user:
        return redirect(url_for("auth.login"))
    
    # STEP 1: DEFINE FIRST (IMPORTANT)
    properties = []
    
    # STEP 2: THEN FETCH DATA
    properties = Property.query.filter_by(listed_by_user_id=user.id).all() if user_id else []
    inquiries = Inquiry.query.join(Property).filter(Property.listed_by_user_id == user.id).all() if user_id else []
    
    # STEP 3: SAFE GUARD AFTER FETCH
    properties = properties if isinstance(properties, list) else []
    inquiries = inquiries if isinstance(inquiries, list) else []
    
    # Calculate total values safely
    total_properties = len(properties) if properties else 0
    total_inquiries = len(inquiries) if inquiries else 0
    
    # Generate chart data
    inquiry_trend = {
        "labels": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "data": [2, 5, 3, 6, 4, 7, 8]  # Mock data - replace with real data
    }
    
    status_counts = {
        "labels": ["Pending", "Responded", "Closed"],
        "data": [5, 3, 2]  # Mock data - replace with real data
    }
    
    # Calculate additional metrics
    total_listings = len(properties) if properties else 0
    available_count = len([p for p in properties if p.status == 'Available']) if properties else 0
    sold_count = len([p for p in properties if p.status == 'Sold']) if properties else 0
    
    context = {
        'user': user,
        'user_role': user.role,
        'my_properties': properties,
        'inquiries': inquiries,              # LIST for looping
        'total_inquiries': total_inquiries,   # COUNT for stats
        'inquiry_trend': inquiry_trend,       # Chart data
        'status_counts': status_counts,       # Chart data
        'total_listings': total_listings,     # Additional metrics
        'available': available_count,
        'sold': sold_count
    }
    
    # STEP 4: ADD SAFE DEFAULTS
    context.setdefault("properties", [])
    context.setdefault("buyer_interest", [])
    
    return render_template('dashboard/seller.html', **context)

@main_bp.route('/dashboard/agent')
@login_required
def agent_dashboard():
    
    user_id = session.get("user_id")
    
    if not user_id:
        return redirect(url_for("auth.login"))
    
    user = User.query.get(user_id)
    
    if not user:
        return redirect(url_for("auth.login"))
    
    # Fetch agent's inquiries only
    agent_inquiries = Inquiry.query.join(Property).filter(Property.listed_by_user_id == user.id).all()
    
    # CRM Pipeline data
    pending_inquiries = [inq for inq in agent_inquiries if inq.status == 'Pending']
    responded_inquiries = [inq for inq in agent_inquiries if inq.status == 'Responded']
    closed_inquiries = [inq for inq in agent_inquiries if inq.status == 'Closed']
    
    # Revenue calculations
    potential_revenue = sum(inq.property.price for inq in agent_inquiries if inq.property and inq.status in ['Pending', 'Responded'])
    closed_revenue = sum(inq.property.price for inq in agent_inquiries if inq.property and inq.status == 'Closed')
    
    # Fetch latest inquiries from Inquiry model
    inquiries = Inquiry.query.order_by(Inquiry.created_at.desc()).limit(10).all()
    
    # Calculate total inquiries for statistics
    total_inquiries = Inquiry.query.count()
    
    # Additional data for agent dashboard upgrades
    total_leads = len(agent_inquiries)
    pending_leads = len(pending_inquiries)
    
    context = {
        'user': user,
        'user_role': user.role,
        'my_properties': Property.query.filter_by(listed_by_user_id=user.id).count(),
        'my_inquiries': Inquiry.query.join(Property).filter(Property.listed_by_user_id == user.id).count(),
        'recent_inquiries': Inquiry.query.join(Property).filter(Property.listed_by_user_id == user.id).order_by(Inquiry.created_at.desc()).limit(5).all(),
        'inquiries': inquiries,  # Add inquiries to context
        'total_inquiries': total_inquiries,  # Add total inquiries count
        # CRM Pipeline data
        'agent_inquiries': agent_inquiries,
        'pending_inquiries': pending_inquiries,
        'responded_inquiries': responded_inquiries,
        'closed_inquiries': closed_inquiries,
        'potential_revenue': potential_revenue,
        'closed_revenue': closed_revenue,
        # Additional data for upgrades
        'total_leads': total_leads,
        'pending_leads': pending_leads
    }
    return render_template('dashboard/agent.html', **context)

@main_bp.route('/dashboard/investor')
@login_required
def investor_dashboard():
    
    user_id = session.get("user_id")
    
    if not user_id:
        return redirect(url_for("auth.login"))
    
    user = User.query.get(user_id)
    
    if not user:
        return redirect(url_for("auth.login"))
    
    context = {
        'user': user,
        'user_role': user.role,
        'total_properties': Property.query.count(),
        'available_properties': Property.query.filter_by(status='Available').count(),
        'recent_properties': Property.query.order_by(Property.created_at.desc()).limit(10).all(),
        'my_inquiries': Inquiry.query.filter_by(user_id=user.id).all()
    }
    return render_template('dashboard/investor.html', **context)

@main_bp.route('/dashboard')
@login_required
def dashboard():
    user_id = session.get("user_id")
    
    if not user_id:
        return redirect(url_for("auth.login"))
    
    user = User.query.get(user_id)
    
    if not user:
        return redirect(url_for("auth.login"))
    
    # Redirect to role-specific dashboard
    if user.role == 'Admin':
        return redirect(url_for('main.admin_dashboard'))
    elif user.role == 'Buyer':
        return redirect(url_for('main.buyer_dashboard'))
    elif user.role == 'Seller':
        return redirect(url_for('main.seller_dashboard'))
    elif user.role == 'Agent':
        return redirect(url_for('main.agent_dashboard'))
    elif user.role == 'Investor':
        return redirect(url_for('main.investor_dashboard'))
    else:
        return render_template('dashboard/default.html', user=user)

@main_bp.route('/properties')
@login_required
def properties():
    page = request.args.get('page', 1, type=int)
    
    # Get filter parameters
    country = request.args.get('country')
    state = request.args.get('state')
    city = request.args.get('city')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    property_type = request.args.get('property_type')
    bhk = request.args.get('bhk', type=int)
    
    # Build query
    query = Property.query.filter_by(status='Available')
    
    # Apply filters
    if country:
        query = query.filter(Property.country.ilike(f'%{country}%'))
    if state:
        query = query.filter(Property.state.ilike(f'%{state}%'))
    if city:
        query = query.filter(Property.city.ilike(f'%{city}%'))
    if min_price:
        query = query.filter(Property.price >= min_price)
    if max_price:
        query = query.filter(Property.price <= max_price)
    if property_type:
        query = query.filter_by(property_type=property_type)
    if bhk:
        query = query.filter_by(bhk=bhk)
    
    # Order by created date (newest first)
    properties = query.order_by(Property.created_at.desc()).paginate(
        page=page, per_page=12, error_out=False
    )
    
    # Get unique values for filter dropdowns
    countries = db.session.query(Property.country).distinct().all()
    states = db.session.query(Property.state).distinct().all()
    cities = db.session.query(Property.city).distinct().all()
    property_types = db.session.query(Property.property_type).distinct().all()
    bhk_options = db.session.query(Property.bhk).distinct().order_by(Property.bhk).all()
    
    return render_template('properties/list.html', 
                         properties=properties,
                         countries=countries,
                         states=states,
                         cities=cities,
                         property_types=property_types,
                         bhk_options=bhk_options)

@main_bp.route('/send-inquiry', methods=['POST'])
def send_inquiry():
    """Handle property inquiry submission"""
    if not session.get("user_id"):
        return redirect("/auth/login")
    
    property_id = request.form.get('property_id')
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    message = request.form.get('message')
    
    if not all([property_id, name, email, message]):
        flash('Please fill in all required fields.', 'danger')
        return redirect(request.referrer or url_for('main.home'))
    
    # Fetch property to get owner
    property = Property.query.get(property_id)
    if not property:
        flash('Property not found.', 'danger')
        return redirect(request.referrer or url_for('main.home'))
    
    # Create new inquiry
    inquiry = Inquiry(
        property_id=property_id,
        user_id=session.get('user_id'),
        owner_id=property.listed_by_user_id,
        name=name,
        email=email,
        phone=phone,
        message=message,
        status='Pending'
    )
    
    db.session.add(inquiry)
    db.session.commit()
    
    flash('Your inquiry has been sent successfully! An agent will contact you soon.', 'success')
    return redirect(request.referrer or url_for('main.home'))

@main_bp.route('/send-inquiry/<int:property_id>', methods=['POST'])
def send_inquiry_with_property_id(property_id):
    """Handle property inquiry submission with property_id in URL"""
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    
    user = User.query.get(session["user_id"])
    property = Property.query.get(property_id)
    
    if not property:
        return "Property not found", 404
    
    message = request.form.get("message")
    
    if not message:
        flash('Please enter a message.', 'danger')
        return redirect(url_for('main.property_detail', property_id=property_id))
    
    inquiry = Inquiry(
        user_id=user.id,
        property_id=property.id,
        message=message,
        status="Pending"
    )
    
    db.session.add(inquiry)
    db.session.commit()
    
    flash("Inquiry sent successfully!", "success")
    
    return redirect(url_for("main.property_detail", property_id=property_id))

@main_bp.route('/inquiry/status/<int:id>/<status>', methods=['GET', 'POST'])
@login_required
def update_inquiry_status(id, status):
    """Update inquiry status"""
    
    inquiry = Inquiry.query.get_or_404(id)
    
    # Verify user owns the property associated with this inquiry
    user_id = session.get('user_id')
    property = Property.query.get(inquiry.property_id)
    if not property or property.listed_by_user_id != user_id:
        flash('Unauthorized action', 'error')
        return redirect(request.referrer or url_for('main.seller_inquiries'))
    
    # Direct string status for Inquiry model
    valid_statuses = ['Pending', 'Responded', 'Closed']
    
    if status in valid_statuses:
        inquiry.status = status
        db.session.commit()
        
        # Flash success message
        status_messages = {
            'responded': 'Inquiry marked as responded',
            'closed': 'Inquiry marked as closed'
        }
        flash(status_messages.get(status, f'Inquiry status updated to {status}'), 'success')
    else:
        flash('Invalid status', 'danger')
    
    return redirect(request.referrer or url_for('main.seller_inquiries'))

@main_bp.route('/inquiry/<int:inquiry_id>')
@login_required
def view_inquiry(inquiry_id):
    """Generic inquiry view for admin and agent"""
    inquiry = Inquiry.query.get_or_404(inquiry_id)
    
    # Check role permissions
    current_user = User.query.get(session.get('user_id'))
    if not current_user:
        return redirect(url_for("auth.login"))
    
    if current_user.role not in ["admin", "agent"]:
        flash("Unauthorized access", "danger")
        return redirect(url_for("main.dashboard"))
    
    # For agents, check if they own the inquiry
    if current_user.role == "agent":
        # Check if inquiry belongs to agent's properties
        if inquiry.property and inquiry.property.listed_by_user_id != current_user.id:
            flash("Unauthorized access to this inquiry", "danger")
            return redirect(url_for("main.dashboard"))
    
    return render_template("inquiry/view.html", inquiry=inquiry)

@main_bp.route('/inquiry/respond/<int:inquiry_id>', methods=['POST'])
@login_required
def respond_inquiry(inquiry_id):
    """Generic inquiry response for admin and agent"""
    inquiry = Inquiry.query.get_or_404(inquiry_id)
    
    # Check role permissions
    current_user = User.query.get(session.get('user_id'))
    if not current_user:
        return redirect(url_for("auth.login"))
    
    if current_user.role not in ["admin", "agent"]:
        flash("Unauthorized access", "danger")
        return redirect(url_for("main.dashboard"))
    
    # For agents, check if they own the inquiry
    if current_user.role == "agent":
        if inquiry.property and inquiry.property.listed_by_user_id != current_user.id:
            flash("Unauthorized access to this inquiry", "danger")
            return redirect(url_for("main.dashboard"))
    
    reply_message = request.form.get('reply_message')
    if reply_message:
        inquiry.reply = reply_message
        inquiry.status = 'Responded'
        db.session.commit()
        flash('Response sent successfully', 'success')
    else:
        flash('Please enter a response', 'danger')
    
    return redirect(url_for('main.view_inquiry', inquiry_id=inquiry_id))

@main_bp.route('/inquiry/close/<int:inquiry_id>')
@login_required
def close_inquiry(inquiry_id):
    """Generic inquiry close for admin and agent"""
    inquiry = Inquiry.query.get_or_404(inquiry_id)
    
    # Check role permissions
    current_user = User.query.get(session.get('user_id'))
    if not current_user:
        return redirect(url_for("auth.login"))
    
    if current_user.role not in ["admin", "agent"]:
        flash("Unauthorized access", "danger")
        return redirect(url_for("main.dashboard"))
    
    # For agents, check if they own the inquiry
    if current_user.role == "agent":
        if inquiry.property and inquiry.property.listed_by_user_id != current_user.id:
            flash("Unauthorized access to this inquiry", "danger")
            return redirect(url_for("main.dashboard"))
    
    inquiry.status = 'Closed'
    db.session.commit()
    flash('Inquiry closed successfully', 'success')
    
    # Redirect back to inquiries list
    return redirect(url_for('main.admin_inquiries') if current_user.role == 'admin' else url_for('main.agent_inquiries'))

@main_bp.route('/lead/<int:id>')
@role_required('Agent')
def lead_conversation(id):
    """Lead conversation page"""
    lead = Inquiry.query.get_or_404(id)
    
    # Create a simple message display from the inquiry
    messages = [{
        'sender': 'client',
        'message': lead.message,
        'created_at': lead.created_at
    }]
    
    return render_template("dashboard/lead_conversation.html", lead=lead, messages=messages)

@main_bp.route('/lead/reply/<int:id>', methods=['POST'])
@role_required('Agent')
def lead_reply(id):
    """Reply to lead conversation"""
    lead = Inquiry.query.get_or_404(id)
    message_text = request.form.get('message')
    
    if not message_text:
        flash('Message is required', 'danger')
        return redirect(url_for('main.lead_conversation', id=id))
    
    # Update inquiry with agent reply in the message field
    lead.message = f"{lead.message}\n\n--- AGENT REPLY ---\n{message_text}"
    lead.status = 'Responded'
    lead.updated_at = datetime.utcnow()
    
    db.session.commit()
    
    flash('Reply sent successfully', 'success')
    return redirect(url_for('main.lead_conversation', id=id))

@main_bp.route('/dashboard/leads')
@role_required('Agent')
def agent_leads():
    """Agent dashboard for managing leads"""
    leads = list(Inquiry.query.order_by(Inquiry.created_at.desc()).all())
    
    return render_template('dashboard/agent_leads.html', leads=leads)

@main_bp.route('/reply-inquiry/<int:lead_id>', methods=['POST'])
@role_required('Agent')
def reply_inquiry(lead_id):
    """Agent reply to lead inquiry"""
    lead = Inquiry.query.get_or_404(lead_id)
    reply_message = request.form.get('reply_message')
    
    if not reply_message:
        flash('Reply message is required.', 'danger')
        return redirect(url_for('main.agent_leads'))
    
    # Update inquiry with reply
    lead.reply = reply_message
    lead.status = 'Responded'
    lead.updated_at = datetime.utcnow()
    
    db.session.commit()
    
    flash('Reply sent successfully!', 'success')
    return redirect(url_for('main.agent_leads'))

@main_bp.route('/seller/inquiries')
@login_required
def seller_inquiries():
    """Seller inquiry management page"""
    user_id = session.get('user_id')
    search = request.args.get('search', '')
    status = request.args.get('status', '')
    
    # Build base query
    query = db.session.query(Inquiry, Property, User).join(Property, Inquiry.property_id == Property.id).join(User, Inquiry.user_id == User.id).filter(Property.listed_by_user_id == user_id)
    
    # Apply search filter
    if search:
        query = query.filter(
            Property.title.ilike(f"%{search}%") |
            User.name.ilike(f"%{search}%")
        )
    
    # Apply status filter
    if status:
        query = query.filter(Inquiry.status == status)
    
    # Order and execute
    inquiries = query.order_by(Inquiry.created_at.desc()).all()
    
    return render_template('dashboard/manage_inquiries.html', inquiries=inquiries, user_type='seller', total_inquiries=len(inquiries))

@main_bp.route('/agent/inquiries')
@login_required
def agent_inquiries():
    """Agent inquiry management page"""
    user_id = session.get('user_id')
    search = request.args.get('search', '')
    status = request.args.get('status', '')
    
    # Build base query
    query = db.session.query(Inquiry, Property, User).join(Property, Inquiry.property_id == Property.id).join(User, Inquiry.user_id == User.id).filter(Property.listed_by_user_id == user_id)
    
    # Apply search filter
    if search:
        query = query.filter(
            Property.title.ilike(f"%{search}%") |
            User.name.ilike(f"%{search}%")
        )
    
    # Apply status filter
    if status:
        query = query.filter(Inquiry.status == status)
    
    # Order and execute
    inquiries = query.order_by(Inquiry.created_at.desc()).all()
    
    return render_template('dashboard/manage_inquiries.html', inquiries=inquiries, user_type='agent', total_inquiries=len(inquiries))

@main_bp.route('/property/inquire/<int:property_id>', methods=['POST'])
def inquire_property(property_id):
    """Handle property inquiry from detail page"""
    property = Property.query.get_or_404(property_id)
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    message = request.form.get('message')
    
    if not all([name, email, message]):
        flash('Please fill in all required fields.', 'danger')
        return redirect(url_for('main.property_detail', property_id=property_id))
    
    # Create new inquiry
    inquiry = Inquiry(
        property_id=property_id,
        user_id=session.get('user_id'),
        owner_id=property.listed_by_user_id,
        name=name,
        email=email,
        phone=phone,
        message=message,
        status='Pending'
    )
    
    db.session.add(inquiry)
    db.session.commit()
    
    flash('Your inquiry has been sent successfully! An agent will contact you soon.', 'success')
    return redirect(url_for('main.property_detail', property_id=property_id))

@main_bp.route('/finance', methods=["GET", "POST"])
@login_required
def finance_advisor():
    """Finance Advisor page with real estate calculators"""
    result = None

    if request.method == "POST":
        price = float(request.form["price"])
        rent = float(request.form["rent"])
        interest = float(request.form["interest"]) / 100 / 12
        years = int(request.form["years"])

        loan_amount = price * 0.8
        months = years * 12

        emi = loan_amount * interest * (1 + interest)**months / ((1 + interest)**months - 1)

        annual_buy_cost = emi * 12
        annual_rent_cost = rent * 12

        recommendation = "Buying makes sense" if annual_buy_cost < annual_rent_cost else "Renting is cheaper"

        result = {
            'emi': round(emi, 2),
            'affordability': {
                'max_loan': loan_amount,
                'monthly_income': loan_amount * 0.4,  # 40% rule
                'affordable_price': loan_amount / 0.8  # 80% loan
            },
            'investment': {
                'property_value': price,
                'down_payment': price * 0.2,
                'expected_appreciation': price * 0.1,  # 10% annual
                'roi_5_years': ((price * 1.1**5) - price) / (price * 0.2) * 100
            },
            'tax': {
                'stamp_duty': price * 0.07,  # 7% stamp duty
                'registration_fee': price * 0.01,  # 1% registration
                'total_tax': price * 0.08
            },
            'rent_vs_buy': {
                'buy_cost': round(annual_buy_cost, 2),
                'rent_cost': round(annual_rent_cost, 2),
                'recommendation': recommendation,
                'savings': round(annual_rent_cost - annual_buy_cost, 2) if annual_buy_cost < annual_rent_cost else 0
            }
        }
        
        # Store result in session for PDF generation
        session['finance_data'] = result

    return render_template('finance_advisor.html', result=result)

@main_bp.route('/property/<int:property_id>')
@login_required
def property_detail(property_id):
    property = Property.query.get_or_404(property_id)
    
    # Initialize similar_properties to prevent UnboundLocalError
    similar_properties = []
    
    # Map database fields to template variables
    property.bedrooms = property.bhk
    property.bathrooms = property.bath
    property.area = property.area_sqft
    
    insight = LocalityInsight.query.filter_by(city=property.city).first()
    facilities = Facility.query.filter_by(city=property.city).order_by(Facility.distance_km.asc()).all()
    
    # AI Price Prediction
    current_price = float(property.price)
    growth_rate = 0.08
    
    year1 = round(current_price * (1 + growth_rate))
    year3 = round(current_price * ((1 + growth_rate) ** 3))
    year5 = round(current_price * ((1 + growth_rate) ** 5))
    
    # Comparable Market Analysis (CMA)
    # Calculate average property price in the same city
    avg_price = db.session.query(
        sa.func.avg(Property.price)
    ).filter(
        Property.city == property.city
    ).scalar()
    
    # Add fallback in case database returns None
    if not avg_price:
        avg_price = property.price
    
    if similar_properties:
        market_avg_price = sum(float(p.price) for p in similar_properties) / len(similar_properties)
    else:
        market_avg_price = float(property.price)
    
    # AI Deal Analyzer - New Implementation
    price_difference = float(property.price) - avg_price
    
    # Calculate deal score based on price difference
    if price_difference <= 0:
        deal_score = 85
    elif price_difference <= avg_price * 0.05:
        deal_score = 70
    elif price_difference <= avg_price * 0.15:
        deal_score = 50
    else:
        deal_score = 30
    
    if price_difference > 0:
        market_position = "Above Market Average"
    else:
        market_position = "Below Market Average"
    
    # Generate recommendations based on deal score
    recommendations = []
    
    if deal_score < 40:
        recommendations.append("Property appears overpriced compared to market average.")
        recommendations.append("Strong negotiation recommended.")
    elif deal_score < 70:
        recommendations.append("Consider negotiating the price.")
        recommendations.append("Review nearby comparable listings.")
    else:
        recommendations.append("Property is priced competitively.")
        recommendations.append("Good investment opportunity.")
    
    deal_analysis = {
        "market_position": market_position,
        "price_difference": price_difference,
        "deal_score": int(deal_score),
        "recommendations": recommendations
    }
    
    # AI Property Recommendation Engine
    price_value = float(property.price)
    
    min_price = price_value * 0.6
    max_price = price_value * 1.4
    
    similar_properties = Property.query.filter(
        Property.city == property.city,
        Property.id != property.id
    ).limit(5).all()
    
    year1 = round(year1)
    year3 = round(year3)
    year5 = round(year5)
    
    prediction = {
        "year1": year1,
        "year3": year3,
        "year5": year5
    }
    
    # AI Insights
    import random
    rating_value = round(random.uniform(7, 9), 1)
    risk_levels = ["Low", "Moderate", "High"]
    risk_level = random.choice(risk_levels)
    confidence_score = round(random.uniform(80, 90), 1)
    
    ai_insights = {
        "investment_rating": rating_value,
        "risk_level": risk_level,
        "confidence_score": confidence_score
    }
    
    # Add facility data
    facilities = {
        "schools": [
            {"name": "City Public School", "distance": "1.1 km"},
            {"name": "Green Valley School", "distance": "1.3 km"}
        ],
        "hospitals": [
            {"name": "Apollo Clinic", "distance": "1.2 km"}
        ],
        "parks": [
            {"name": "Central Park", "distance": "0.7 km"}
        ],
        "metro": [
            {"name": "City Metro Station", "distance": "0.5 km"}
        ]
    }
    
    # Analytics Engine Integration
    analytics = {
        "investment_rating": investment_rating(),
        "rental_yield": rental_yield(),
        "growth": growth_score(10)
    }
    
    return render_template('properties/detail.html', 
                         property=property, 
                         insight=insight, 
                         facilities=facilities,
                         prediction=prediction,
                         ai_insights=ai_insights,
                         year1=year1,
                         year3=year3,
                         year5=year5,
                         deal_analysis=deal_analysis,
                         similar_properties=similar_properties,
                         avg_price=avg_price,
                         price_difference=price_difference,
                         market_position=market_position,
                         analytics=analytics)

@main_bp.route('/ai-property-advisor/<int:property_id>', methods=['POST'])
def ai_property_advisor(property_id):
    """AI Property Advisor - Answer buyer questions about properties"""
    property = Property.query.get_or_404(property_id)
    
    question = request.form.get("question")
    price = float(property.price)
    
    if "overpriced" in question.lower():
        answer = "Based on market estimates, this property appears slightly overpriced but still within negotiation range."
    elif "rent" in question.lower():
        estimated_rent = round(price * 0.003)
        answer = f"Estimated monthly rent could be around ₹{estimated_rent:,} based on typical rental yield."
    elif "investment" in question.lower():
        answer = "This property shows moderate investment potential due to its price forecast and locality growth."
    elif "negotiate" in question.lower():
        answer = "Yes. Based on AI deal analysis, negotiating closer to the suggested fair price range would be reasonable."
    else:
        answer = "This property has good long-term potential based on location growth trends and forecasted appreciation."
    
    return jsonify({"answer": answer})

@main_bp.route('/favorite/<int:property_id>')
@login_required
def add_favorite(property_id):
    
    user_id = session.get("user_id")
    
    existing = Favorite.query.filter_by(
        user_id=user_id,
        property_id=property_id
    ).first()
    
    if not existing:
        fav = Favorite(
            user_id=user_id,
            property_id=property_id
        )
        db.session.add(fav)
        db.session.commit()
        flash('Property added to favorites!', 'success')
    else:
        flash('Property already in favorites!', 'info')
    
    return redirect(request.referrer or url_for('main.properties'))

@main_bp.route('/favorite/remove/<int:property_id>')
@login_required
def remove_favorite(property_id):
    
    user_id = session.get("user_id")
    
    fav = Favorite.query.filter_by(
        user_id=user_id,
        property_id=property_id
    ).first()
    
    if fav:
        db.session.delete(fav)
        db.session.commit()
        flash('Property removed from favorites!', 'success')
    
    return redirect(request.referrer or url_for('main.favorites'))

@main_bp.route('/favorites')
@login_required
def favorites():
    """Display user's favorite properties"""
    user_id = session.get("user_id")
    
    favorites = Favorite.query.filter_by(
        user_id=user_id
    ).order_by(Favorite.created_at.desc()).all()
    
    return render_template('favorites.html', favorites=favorites)

@main_bp.route('/locality/<city>')
@login_required
def locality_overview(city):
    """Display locality overview with analytics and insights"""
    from models import Property
    
    properties = Property.query.filter_by(city=city).all()
    total_properties = len(properties)
    
    # Calculate prices
    prices = [p.price for p in properties]
    
    if prices:
        avg_price = sum(prices) / len(prices)
    else:
        avg_price = 0
    
    listing_count = len(properties)
    
    # Calculate AI metrics
    investment_score = min(9.5, 6 + listing_count * 0.3)
    price_growth = round(10 + listing_count * 0.8, 1)
    rental_yield = round(2.5 + listing_count * 0.15, 1)
    demand_score = "High Buyer Interest" if listing_count >= 3 else "Moderate Demand"
    
    # Add recommendation logic
    if investment_score >= 8:
        recommendation = "Strong Investment Opportunity"
        recommendation_color = "success"
    elif investment_score >= 6:
        recommendation = "Moderate Investment Potential"
        recommendation_color = "warning"
    else:
        recommendation = "High Risk Investment Area"
        recommendation_color = "danger"
    
    # Replace locality_ai dictionary
    locality_ai = {
        "investment_score": f"{investment_score} / 10",
        "price_growth": f"{price_growth}%",
        "rental_yield": f"{rental_yield}%",
        "metro_distance": "2.1 km",
        "demand": demand_score,
        "analysis": f"{city} shows strong growth potential with {listing_count} active listings and rising demand.",
        "recommendation": recommendation,
        "recommendation_color": recommendation_color
    }
    
    locality_ranking = [
        {"name": "Bangalore", "score": 8.6},
        {"name": "Pune", "score": 8.2},
        {"name": "Hyderabad", "score": 7.9},
        {"name": "Mumbai", "score": 7.6},
        {"name": "Chennai", "score": 7.4}
    ]
    
    return render_template(
        'locality_overview.html',
        city=city,
        properties=properties,
        total_properties=total_properties,
        avg_price=avg_price,
        locality_ai=locality_ai,
        locality_ranking=locality_ranking
    )

@main_bp.route('/localities')
@login_required
def localities():
    """Display all available localities with property counts"""
    from models import Property
    from sqlalchemy import func
    
    cities = (
        db.session.query(Property.city, func.count(Property.id))
        .group_by(Property.city)
        .all()
    )
    
    return render_template('localities.html', cities=cities)

@main_bp.route('/compare/result')
@login_required
def compare_result():
    """Display comparison results for selected properties"""
    # Get property IDs from query parameters
    property_ids_str = request.args.get('ids', '')
    
    if not property_ids_str:
        return render_template('properties/compare_result.html', properties=[])
    
    # Parse property IDs
    property_ids = [int(id.strip()) for id in property_ids_str.split(',') if id.strip()]
    
    if len(property_ids) < 2:
        return render_template('properties/compare_result.html', properties=[])
    
    if len(property_ids) > 4:
        property_ids = property_ids[:4]
    
    # Fetch properties from database
    properties = Property.query.filter(Property.id.in_(property_ids)).all()
    
    # Store selected properties in session for PDF generation
    session['compare_data'] = [
        {
            'id': prop.id,
            'title': prop.title or f'Property {prop.id}',
            'price': float(prop.price) if prop.price else 0,
            'area_sqft': float(prop.area_sqft) if prop.area_sqft else 0,
            'city': prop.city or 'Unknown',
            'property_type': prop.property_type or 'Unknown'
        } for prop in properties
    ]
    
    return render_template('properties/compare_result.html', properties=properties)

@main_bp.route('/compare/selected')
@login_required
def get_selected_properties():
    """Get currently selected properties for comparison"""
    compare_list = session.get('compare_properties', [])
    properties = Property.query.filter(Property.id.in_(compare_list)).all() if compare_list else []
    
    return jsonify({'properties': [
        {
            'id': prop.id,
            'title': prop.title,
            'price': float(prop.price),
            'city': prop.city,
            'property_type': prop.property_type,
            'bhk': prop.bhk,
            'area_sqft': prop.area_sqft,
            'price_per_sqft': float(prop.price_per_sqft),
            'amenities': prop.amenities
        }
        for prop in properties
    ]})

@main_bp.route('/compare/add/<int:property_id>', methods=['POST'])
def add_to_compare(property_id):
    property = Property.query.get_or_404(property_id)
    compare_list = session.get('compare_properties', [])
    if property_id not in compare_list:
        compare_list.append(property_id)
        session['compare_properties'] = compare_list
    return jsonify({'success': True})

@main_bp.route('/compare/remove/<int:property_id>', methods=['POST'])
def remove_from_compare(property_id):
    compare_list = session.get('compare_properties', [])
    if property_id in compare_list:
        compare_list.remove(property_id)
        session['compare_properties'] = compare_list
    return jsonify({'success': True})

# Property management routes
@main_bp.route('/dashboard/add-property', methods=['GET', 'POST'])
@role_required('Seller', 'Agent')
def add_property():
    if request.method == 'POST':
        try:
            # Get form data
            property_data = {
                'title': request.form.get('title'),
                'description': request.form.get('description'),
                'country': request.form.get('country', 'India'),
                'state': request.form.get('state'),
                'city': request.form.get('city'),
                'locality': request.form.get('locality'),
                'full_address': request.form.get('full_address'),
                'latitude': float(request.form.get('latitude')) if request.form.get('latitude') else None,
                'longitude': float(request.form.get('longitude')) if request.form.get('longitude') else None,
                'property_type': request.form.get('property_type'),
                'bhk': int(request.form.get('bhk')),
                'bath': int(request.form.get('bath')),
                'area_sqft': int(request.form.get('area_sqft')),
                'price': float(request.form.get('price')),
                'year_built': int(request.form.get('year_built')) if request.form.get('year_built') else None,
                'floor': request.form.get('floor'),
                'furnishing': request.form.get('furnishing'),
                'parking': request.form.get('parking'),
                'balcony': request.form.get('balcony'),
                'amenities': request.form.get('amenities'),
                'listed_by_user_id': session.get('user_id')
            }
            
            # Calculate price per sqft
            if property_data['area_sqft'] > 0:
                property_data['price_per_sqft'] = property_data['price'] / property_data['area_sqft']
            
            # Create new property
            new_property = Property(**property_data)
            
            db.session.add(new_property)
            db.session.commit()
            
            # Handle image uploads
            UPLOAD_FOLDER = "static/uploads/properties"
            
            # Save main image
            main_image = request.files.get("main_image")
            
            if main_image and main_image.filename != "":
                filename = secure_filename(main_image.filename)
                path = os.path.join(UPLOAD_FOLDER, filename)
                main_image.save(path)
                
                img = PropertyImage(
                    property_id=new_property.id,
                    image_path=path,
                    is_main=True
                )
                db.session.add(img)
            
            # Save gallery images
            gallery_images = request.files.getlist("gallery_images")
            
            for image in gallery_images:
                if image.filename != "":
                    filename = secure_filename(image.filename)
                    path = os.path.join(UPLOAD_FOLDER, filename)
                    image.save(path)
                    
                    img = PropertyImage(
                        property_id=new_property.id,
                        image_path=path,
                        is_main=False
                    )
                    db.session.add(img)
            
            # Commit after uploads
            db.session.commit()
            
            flash('Property added successfully!', 'success')
            return redirect(url_for('main.property_detail', property_id=new_property.id))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding property: {str(e)}', 'danger')
    
    return render_template('properties/add.html')

@main_bp.route('/dashboard/edit-property/<int:property_id>', methods=['GET', 'POST'])
def edit_property(property_id):
    property = Property.query.get_or_404(property_id)
    
    # Check if user can edit this property
    user = User.query.get(session.get('user_id'))
    if not (user.is_admin() or property.listed_by_user_id == user.id):
        flash('You do not have permission to edit this property.', 'danger')
        return redirect(url_for('main.property_detail', property_id=property_id))
    
    if request.method == 'POST':
        try:
            # Update property data
            property.title = request.form.get('title')
            property.description = request.form.get('description')
            property.country = request.form.get('country', 'India')
            property.state = request.form.get('state')
            property.city = request.form.get('city')
            property.locality = request.form.get('locality')
            property.full_address = request.form.get('full_address')
            property.latitude = float(request.form.get('latitude')) if request.form.get('latitude') else None
            property.longitude = float(request.form.get('longitude')) if request.form.get('longitude') else None
            property.property_type = request.form.get('property_type')
            property.bhk = int(request.form.get('bhk'))
            property.area_sqft = int(request.form.get('area_sqft'))
            property.price = float(request.form.get('price'))
            property.year_built = int(request.form.get('year_built')) if request.form.get('year_built') else None
            property.floor = request.form.get('floor')
            property.furnishing = request.form.get('furnishing')
            property.parking = request.form.get('parking')
            property.balcony = request.form.get('balcony')
            property.amenities = request.form.get('amenities')
            
            # Recalculate price per sqft
            if property.area_sqft > 0:
                property.price_per_sqft = property.price / property.area_sqft
            
            db.session.commit()
            
            flash('Property updated successfully!', 'success')
            return redirect(url_for('main.property_detail', property_id=property.id))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating property: {str(e)}', 'danger')
    
    return render_template('properties/edit.html', property=property)

@main_bp.route('/admin/users')
@role_required('Admin')
def admin_users():
    role = request.args.get("role")
    search = request.args.get("search")
    
    query = User.query
    
    if role and role != "All":
        query = query.filter(User.role == role)
    
    if search:
        query = query.filter(User.name.ilike(f"%{search}%"))
    
    page = request.args.get("page", 1, type=int)
    users = query.paginate(page=page, per_page=10)
    
    return render_template('admin/users.html', users=users)

@main_bp.route('/admin/properties')
@role_required('Admin')
def admin_properties():
    status = request.args.get("status")
    type = request.args.get("type")
    search = request.args.get("search")
    
    query = Property.query
    
    if status and status != "All":
        query = query.filter(Property.status == status)
    
    if type and type != "All":
        query = query.filter(Property.property_type == type)
    
    if search:
        query = query.filter(Property.title.ilike(f"%{search}%"))
    
    page = request.args.get("page", 1, type=int)
    properties = query.paginate(page=page, per_page=10)
    
    return render_template('admin/properties.html', properties=properties)

@main_bp.route('/admin/inquiries')
@role_required('Admin')
def admin_inquiries():
    page = request.args.get('page', 1, type=int)
    inquiries_pagination = Inquiry.query.order_by(Inquiry.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    return render_template("agent/inquiries.html", inquiries=inquiries_pagination.items, pagination=inquiries_pagination)

@main_bp.route('/agent/inquiry/<int:inquiry_id>', methods=['GET', 'POST'])
@role_required('Agent')
def agent_inquiry_detail(inquiry_id):
    """Agent inquiry detail and action handling"""
    user_id = session.get("user_id")
    
    if not user_id:
        return redirect(url_for("auth.login"))
    
    user = User.query.get(user_id)
    
    if not user:
        return redirect(url_for("auth.login"))
    
    inquiry = Inquiry.query.get(inquiry_id)
    
    if not inquiry:
        return "Inquiry not found", 404
    
    # Verify agent owns this inquiry
    if inquiry.owner_id != user_id:
        return "Access denied", 403
    
    if request.method == 'POST':
        status = request.form.get("status")
        reply = request.form.get("reply")
        
        if status:
            inquiry.status = status
        
        if reply:
            inquiry.reply = reply
        
        inquiry.updated_at = datetime.utcnow()
        db.session.commit()
        
        return redirect(url_for('main.agent_inquiries'))
    
    return render_template("agent/inquiry_detail.html", inquiry=inquiry)

# API endpoints for AJAX requests
@main_bp.route('/api/search')
def api_search():
    query = request.args.get('q', '')
    properties = Property.query.filter(
        Property.title.ilike(f'%{query}%') |
        Property.description.ilike(f'%{query}%') |
        Property.city.ilike(f'%{query}%')
    ).limit(10).all()
    
    return jsonify([{
        'id': p.id,
        'title': p.title,
        'price': float(p.price),
        'city': p.city,
        'address': p.address
    } for p in properties])

@main_bp.route('/api/map-properties')
def api_map_properties():
    properties = Property.query.filter_by(status='Available').all()
    
    return jsonify([{
        'id': p.id,
        'title': p.title,
        'price': float(p.price),
        'lat': p.latitude,
        'lng': p.longitude,
        'address': p.address,
        'city': p.city
    } for p in properties if p.latitude and p.longitude])

@main_bp.route('/compare')
@login_required
def compare_properties():
    """Compare properties selector page"""
    # Get filter parameters from request.args
    city = request.args.get('city')
    property_type = request.args.get('property_type')
    bhk = request.args.get('bhk')
    price_range = request.args.get('price_range')
    
    # Build query dynamically
    query = Property.query
    
    # Apply city filter
    if city and city != "All Cities":
        query = query.filter(Property.city == city)
    
    # Apply property type filter
    if property_type and property_type != "All Types":
        query = query.filter(Property.property_type == property_type)
    
    # Apply BHK filter
    if bhk and bhk != "All BHK":
        query = query.filter(Property.bhk == bhk)
    
    # Apply price range filter
    if price_range and price_range != "All Prices":
        try:
            min_price, max_price = map(int, price_range.split('-'))
            query = query.filter(Property.price >= min_price, Property.price <= max_price)
        except (ValueError, IndexError):
            pass  # Invalid price range, ignore
    
    # Execute query
    properties = query.all()
    
    return render_template('properties/compare_select.html', properties=properties)

@main_bp.route('/compare/clear', methods=['POST'])
def clear_comparison():
    """Clear property comparison list"""
    session['compare_properties'] = []
    return jsonify({'success': True})

@main_bp.route('/compare/count')
@login_required
def get_compare_count():
    """Get current comparison count"""
    compare_list = session.get('compare_properties', [])
    return jsonify({'count': len(compare_list)})

@main_bp.route('/map-search')
@login_required
def map_search():
    """Map search page for exploring properties geographically"""
    properties = Property.query.all()
    
    # Convert properties to dictionaries for JSON serialization
    properties_data = [
        {
            "id": prop.id,
            "title": prop.title,
            "price": float(prop.price),
            "latitude": prop.latitude,
            "longitude": prop.longitude,
            "city": prop.city,
            "state": prop.state,
            "full_address": prop.full_address,
            "property_type": prop.property_type,
            "status": prop.status
        }
        for prop in properties if prop.latitude and prop.longitude  # Only include properties with coordinates
    ]
    
    return render_template(
        "properties/map_search.html",
        properties=properties_data
    )

# Admin User Management API Routes
@main_bp.route('/api/admin/user/<int:user_id>')
@role_required('Admin')
def admin_user_details(user_id):
    user = User.query.get_or_404(user_id)

    return jsonify({
        "id": user.id,
        "name": user.name or "",
        "email": user.email or "",
        "role": user.role or "",
        "active": user.active or False
    })

@main_bp.route('/api/admin/user/<int:user_id>/toggle', methods=['POST'])
@role_required('Admin')
def api_admin_toggle_user_status(user_id):
    """Toggle user active status"""
    user = User.query.get_or_404(user_id)
    
    user.active = not user.is_active
    db.session.commit()
    
    return jsonify({"success": True, "active": user.active})

@main_bp.route('/admin/user/<int:user_id>')
@role_required('Admin')
def admin_user_detail(user_id):
    """Admin user detail page"""
    user = User.query.get_or_404(user_id)
    return render_template('admin/user_detail.html', user=user)

@main_bp.route('/api/admin/user/<int:user_id>/role', methods=['POST'])
@role_required('Admin')
def api_admin_change_user_role(user_id):
    """Change user role"""
    user = User.query.get_or_404(user_id)
    
    role = request.json.get("role")
    user.role = role
    db.session.commit()
    
    return jsonify({"success": True, "role": user.role})

# Admin Property Management API Routes
@main_bp.route('/api/admin/property/<int:property_id>/approve', methods=['POST'])
@role_required('Admin')
def api_admin_approve_property(property_id):
    """Approve property and set status to Available"""
    property = Property.query.get_or_404(property_id)
    
    old_status = property.status
    property.status = 'Available'
    property.updated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': f'Property approved and set to Available',
        'old_status': old_status,
        'new_status': property.status
    })

@main_bp.route('/api/admin/property/<int:property_id>/reject', methods=['POST'])
@role_required('Admin')
def api_admin_reject_property(property_id):
    """Reject property and set status to Pending"""
    property = Property.query.get_or_404(property_id)
    
    old_status = property.status
    property.status = 'Pending'
    property.updated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': f'Property rejected and set to Pending',
        'old_status': old_status,
        'new_status': property.status
    })

@main_bp.route('/api/admin/property/<int:property_id>/delete', methods=['POST'])
@role_required('Admin')
def api_admin_delete_property(property_id):
    """Delete property completely"""
    property = Property.query.get_or_404(property_id)
    
    # Store property info for response
    property_info = {
        'id': property.id,
        'title': property.title,
        'owner': property.owner.name if property.owner else 'Unknown'
    }
    
    # Delete the property
    db.session.delete(property)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': f'Property "{property_info["title"]}" deleted successfully',
        'deleted_property': property_info
    })


@main_bp.route("/localities")
def localities_list():
    localities = Locality.query.all()
    
    return render_template(
        "localities/list.html",
        localities=localities
    )


@main_bp.route("/localities/<int:locality_id>")
def locality_detail(locality_id):
    locality = Locality.query.get_or_404(locality_id)
    
    properties = Property.query.filter_by(city=locality.city).limit(10)
    
    return render_template(
        "localities/overview.html",
        locality=locality,
        properties=properties
    )

@main_bp.route("/compare-localities")
@login_required
def compare_localities():
    cities = [
        {"name": "Bangalore", "price": 40999188, "growth": 14.3, "yield": 3.8, "score": 8.6},
        {"name": "Pune", "price": 30147862, "growth": 11.6, "yield": 2.8, "score": 8.2},
        {"name": "Hyderabad", "price": 35600000, "growth": 12.9, "yield": 3.1, "score": 7.9},
        {"name": "Mumbai", "price": 51200000, "growth": 9.8, "yield": 2.4, "score": 7.6},
        {"name": "Chennai", "price": 28400000, "growth": 10.7, "yield": 2.9, "score": 7.4},
    ]

    return render_template(
        "localities/compare.html",
        cities=cities
    )

@main_bp.route("/ai-predictions")
@login_required
def ai_predictions():
    predictions = {
        "top_growth": [
            {"city": "Bangalore", "growth": "14.3%"},
            {"city": "Hyderabad", "growth": "12.9%"},
            {"city": "Pune", "growth": "11.6%"}
        ],

        "rental_leaders": [
            {"city": "Bangalore", "yield": "3.8%"},
            {"city": "Pune", "yield": "2.8%"},
            {"city": "Chennai", "yield": "2.9%"}
        ],

        "investment_rank": [
            {"city": "Bangalore", "score": 8.6},
            {"city": "Pune", "score": 8.2},
            {"city": "Hyderabad", "score": 7.9},
            {"city": "Mumbai", "score": 7.6},
            {"city": "Chennai", "score": 7.4}
        ],

        "market_signal": "Residential demand remains strong in Bangalore and Pune due to IT expansion and infrastructure growth."
    }

    # Global Analytics Engine Integration
    analytics = {
        "investment_rating": investment_rating(),
        "rental_yield": rental_yield(),
        "growth": growth_score(10)
    }

    return render_template(
        "ai/predictions.html",
        predictions=predictions,
        analytics=analytics
    )

# Finance Calculator Routes
@main_bp.route('/finance/emi')
def emi_calculator():
    return render_template('finance/emi.html')

@main_bp.route('/finance/affordability')
def affordability_calculator():
    return render_template('finance/affordability.html')

@main_bp.route('/finance/investment')
def investment_calculator():
    return render_template('finance/investment.html')

@main_bp.route('/finance/yield')
def yield_calculator():
    return render_template('finance/yield.html')

@main_bp.route('/finance/rent-vs-buy')
def rent_vs_buy_calculator():
    return render_template('finance/rent_vs_buy.html')

@main_bp.route('/finance/tax', methods=['GET', 'POST'])
def tax_estimator():

    result = None

    if request.method == "POST":

        price = float(request.form.get("price"))
        stamp = float(request.form.get("stamp"))
        registration = float(request.form.get("registration"))

        stamp_cost = price * (stamp / 100)
        registration_cost = price * (registration / 100)

        total_tax = stamp_cost + registration_cost

        result = {
            "price": price,
            "stamp_cost": round(stamp_cost,2),
            "registration_cost": round(registration_cost,2),
            "total_tax": round(total_tax,2)
        }

    return render_template("finance/tax.html", result=result)

@main_bp.route('/finance/maintenance')
def maintenance_calculator():
    return render_template('finance/maintenance.html')

@main_bp.route('/finance/maintenance', methods=['GET', 'POST'])
def maintenance_calculator_post():
    """Maintenance cost calculator with session storage"""
    result = None
    
    if request.method == 'POST':
        property_value = float(request.form.get('property_value', 0))
        yearly_maintenance = float(request.form.get('yearly_maintenance', 0))
        
        if property_value > 0 and yearly_maintenance > 0:
            # Calculate maintenance as percentage of property value
            maintenance_percentage = (yearly_maintenance / property_value) * 100
            
            result = {
                'property_value': property_value,
                'yearly_maintenance': yearly_maintenance,
                'maintenance_percentage': round(maintenance_percentage, 2),
                'monthly_maintenance': round(yearly_maintenance / 12, 2),
                'recommendation': 'Low' if maintenance_percentage < 1 else 'Moderate' if maintenance_percentage < 2 else 'High'
            }
            
            # Store result in session for PDF generation
            session['finance_data'] = result
    
    return render_template('finance/maintenance.html', result=result)

@main_bp.route('/ai/interior-design', methods=['GET','POST'])
@login_required
def interior_design_advisor():
    result = None

    if request.method == 'POST':
        room_type = request.form.get('room_type')
        style = request.form.get('style')
        budget_text = request.form.get('budget')
        area = request.form.get('area')
        
        # Convert budget text to numeric values
        if budget_text == "Low":
            budget = 500
        elif budget_text == "Medium":
            budget = 1200
        elif budget_text == "High":
            budget = 2500
        else:
            budget = 1000
        
        area = int(area)

        result = generate_design(room_type, style, budget, area)
        
        # Store result in session for PDF generation
        session['interior_data'] = {
            'type': room_type,
            'budget': budget,
            'area': area,
            'result': result
        }

    return render_template(
        'ai/interior_design.html',
        result=result
    )

@main_bp.route("/ai/development-advisor", methods=["GET","POST"])
@login_required
def development_advisor():
    result = None

    if request.method == "POST":
        land_area = float(request.form.get("land_area"))
        fsi = float(request.form.get("fsi"))
        construction_cost = float(request.form.get("construction_cost"))
        selling_price = float(request.form.get("selling_price"))

        total_build_area = land_area * fsi

        total_construction_cost = total_build_area * construction_cost

        total_sale_value = total_build_area * selling_price

        profit = total_sale_value - total_construction_cost

        roi = (profit / total_construction_cost) * 100

        # Enhanced calculations
        floors_possible = int(fsi)
        estimated_units = int(total_build_area / 1000)
        construction_timeline = floors_possible * 4  # 4 months per floor
        
        # Risk indicator based on ROI
        if roi < 15:
            risk_rating = "Low Profit"
        elif roi <= 30:
            risk_rating = "Moderate"
        else:
            risk_rating = "High Potential"

        result = {
            "total_build_area": int(total_build_area),
            "floors_possible": floors_possible,
            "estimated_units": estimated_units,
            "construction_cost": int(total_construction_cost),
            "sale_value": int(total_sale_value),
            "profit": int(profit),
            "roi": round(roi,2),
            "risk_rating": risk_rating,
            "construction_timeline": f"{construction_timeline} months"
        }
        
        # Store result in session for PDF generation
        session['development_data'] = result

    return render_template(
        "ai/development_advisor.html",
        result=result
    )

@main_bp.route("/favorites/toggle/<int:property_id>", methods=["POST"])
def toggle_favorite(property_id):
    """Toggle favorite status for a property"""
    try:
        # Check if property is already favorited by current user
        # This is a placeholder - in a real app, you'd check the database
        # For now, we'll just return a success response
        
        # In a real implementation:
        # favorite = Favorite.query.filter_by(user_id=current_user.id, property_id=property_id).first()
        # if favorite:
        #     db.session.delete(favorite)
        #     is_favorited = False
        # else:
        #     favorite = Favorite(user_id=current_user.id, property_id=property_id)
        #     db.session.add(favorite)
        #     is_favorited = True
        # db.session.commit()
        
        # Placeholder response - toggle the status
        is_favorited = True  # This would be determined by database query
        
        return jsonify({
            "success": True,
            "is_favorited": is_favorited,
            "message": "Property added to favorites" if is_favorited else "Property removed from favorites"
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": "Failed to toggle favorite status"
        }), 500

def generate_design(room_type, style, budget, area):
    """Generate interior design recommendations"""
    
    # Design recommendations based on room type and style
    recommendations = {
        'Living Room': {
            'Modern': {
                'furniture': ['L-shaped sofa', 'Coffee table', 'TV unit', 'Bookshelf'],
                'colors': ['White', 'Beige', 'Wood accents', 'Gray'],
                'lighting': ['Cove lights', 'Pendant lights', 'Floor lamp'],
                'budget_range': f"₹{int(int(budget) * 0.3):,} - ₹{int(int(budget) * 0.4):,}"
            },
            'Traditional': {
                'furniture': ['Wooden sofa', 'Center table', 'Display cabinet'],
                'colors': ['Brown', 'Cream', 'Gold accents'],
                'lighting': ['Chandelier', 'Wall sconces', 'Table lamps'],
                'budget_range': f"₹{int(int(budget) * 0.4):,} - ₹{int(int(budget) * 0.5):,}"
            }
        },
        'Bedroom': {
            'Modern': {
                'furniture': ['Platform bed', 'Wardrobe', 'Dressing table'],
                'colors': ['White', 'Blue', 'Gray'],
                'lighting': ['LED strips', 'Bedside lamps', 'Ceiling light'],
                'budget_range': f"₹{int(int(budget) * 0.2):,} - ₹{int(int(budget) * 0.3):,}"
            },
            'Traditional': {
                'furniture': ['Wooden bed', 'Almirah', 'Side tables'],
                'colors': ['Brown', 'Beige', 'Maroon'],
                'lighting': ['Chandelier', 'Wall lamps', 'Study lamp'],
                'budget_range': f"₹{int(int(budget) * 0.3):,} - ₹{int(int(budget) * 0.4):,}"
            }
        }
    }
    
    # Get recommendations for the selected room type and style
    room_recommendations = recommendations.get(room_type, {}).get(style, {
        'furniture': ['Basic furniture set'],
        'colors': ['Neutral colors'],
        'lighting': ['Standard lighting'],
        'budget_range': f"₹{int(int(budget) * 0.25):,} - ₹{int(int(budget) * 0.35):,}"
    })
    
    return {
        'room_type': room_type,
        'style': style,
        'area': area,
        'budget': budget,
        'recommendations': room_recommendations
    }

def generate_design_plan(room_type, design_style, budget, room_area):
    """Placeholder AI logic for interior design recommendations"""
    
    # Design recommendations based on room type and style
    recommendations = {
        'Living Room': {
            'Modern': {
                'furniture': ['L-shaped sofa', 'Coffee table', 'TV unit', 'Bookshelf'],
                'colors': ['White', 'Beige', 'Wood accents', 'Gray'],
                'lighting': ['Cove lights', 'Pendant lights', 'Floor lamp'],
                'materials': ['Wood', 'Metal', 'Glass', 'Fabric'],
                'cost_range': '₹2L – ₹3L'
            },
            'Minimalist': {
                'furniture': ['Simple sofa', 'Glass coffee table', 'Wall-mounted TV', 'Minimal shelves'],
                'colors': ['White', 'Light gray', 'Black accents'],
                'lighting': ['Recessed lights', 'Natural light'],
                'materials': ['Wood', 'Concrete', 'Glass'],
                'cost_range': '₹1.5L – ₹2.5L'
            },
            'Luxury': {
                'furniture': ['Premium leather sofa', 'Marble coffee table', 'Custom entertainment unit', 'Display cabinets'],
                'colors': ['Gold accents', 'Deep blue', 'Cream', 'Marble white'],
                'lighting': ['Chandelier', 'Wall sconces', 'Accent lighting'],
                'materials': ['Marble', 'Leather', 'Brass', 'Silk'],
                'cost_range': '₹5L – ₹8L'
            }
        },
        'Bedroom': {
            'Modern': {
                'furniture': ['Platform bed', 'Wardrobe', 'Dressing table', 'Nightstands'],
                'colors': ['Soft gray', 'White', 'Wood tones'],
                'lighting': ['LED strips', 'Bedside lamps', 'Ceiling light'],
                'materials': ['Wood', 'Upholstery', 'Metal'],
                'cost_range': '₹1.5L – ₹2.5L'
            },
            'Scandinavian': {
                'furniture': ['Simple bed frame', 'Wardrobe', 'Small desk', 'Cozy chair'],
                'colors': ['White', 'Light wood', 'Pastel accents'],
                'lighting': ['Pendant light', 'Table lamp', 'Natural light'],
                'materials': ['Light wood', 'Cotton', 'Wool'],
                'cost_range': '₹1L – ₹2L'
            }
        },
        'Kitchen': {
            'Modern': {
                'furniture': ['Modular cabinets', 'Kitchen island', 'Built-in appliances', 'Breakfast counter'],
                'colors': ['White', 'Gray', 'Black accents'],
                'lighting': ['Under-cabinet lights', 'Pendant lights', 'Task lighting'],
                'materials': ['Quartz', 'Wood', 'Stainless steel'],
                'cost_range': '₹3L – ₹5L'
            },
            'Industrial': {
                'furniture': ['Metal cabinets', 'Concrete island', 'Open shelving', 'Bar stools'],
                'colors': ['Gray', 'Black', 'Brass accents'],
                'lighting': ['Edison bulbs', 'Track lighting'],
                'materials': ['Metal', 'Concrete', 'Reclaimed wood'],
                'cost_range': '₹2.5L – ₹4L'
            }
        }
    }
    
    # Get recommendations for the selected room and style
    room_recommendations = recommendations.get(room_type, {}).get(design_style, {
        'furniture': ['Basic furniture set'],
        'colors': ['Neutral palette'],
        'lighting': ['Standard lighting'],
        'materials': ['Standard materials'],
        'cost_range': '₹1L – ₹2L'
    })
    
    # Adjust cost based on budget
    if budget == 'Low':
        room_recommendations['cost_range'] = f"₹{int(float(room_recommendations['cost_range'].split('–')[0].replace('₹', '').replace('L', '')) * 0.7)}L – ₹{int(float(room_recommendations['cost_range'].split('–')[1].replace('₹', '').replace('L', '')) * 0.7)}L"
    elif budget == 'High':
        room_recommendations['cost_range'] = f"₹{int(float(room_recommendations['cost_range'].split('–')[0].replace('₹', '').replace('L', '')) * 1.5)}L – ₹{int(float(room_recommendations['cost_range'].split('–')[1].replace('₹', '').replace('L', '')) * 1.5)}L"
    
    return {
        'title': f"{design_style} {room_type} Design",
        'furniture': room_recommendations['furniture'],
        'colors': room_recommendations['colors'],
        'lighting': room_recommendations['lighting'],
        'materials': room_recommendations['materials'],
        'cost_range': room_recommendations['cost_range'],
        'room_area': room_area,
        'budget': budget
    }


# Reports Routes
@main_bp.route('/reports/properties')
@login_required
def reports_properties():
    """Property reports page"""
    return render_template('reports/properties.html')

@main_bp.route('/reports/interior')
@login_required
def reports_interior():
    """Interior design reports page"""
    return render_template('reports/interior.html')

@main_bp.route('/reports/development')
@login_required
def reports_development():
    """Development feasibility reports page"""
    return render_template('reports/development.html')

# Report Builder Routes
@main_bp.route('/reports')
@login_required
def reports():
    """Reports main page - show list of reports"""
    reports = Report.query.filter_by(user_id=session['user_id']).order_by(Report.created_at.desc()).all()
    return render_template('reports/list.html', reports=reports)

@main_bp.route('/reports/builder')
@login_required
def reports_builder():
    """Report builder page"""
    properties = Property.query.filter_by(status='Available').all()
    return render_template('reports/builder.html', properties=properties)

@main_bp.route('/reports/generate', methods=['POST'])
@login_required
def generate_report():
    """Generate comprehensive investment report"""
    try:
        # Ensure reports directory exists
        reports_dir = os.path.join('static', 'reports')
        os.makedirs(reports_dir, exist_ok=True)
        
        report_title = request.form.get('report_title', '').strip()
        property_id = request.form.get('property_id')
        modules = request.form.getlist('modules')
        
        # Enhanced validation
        if not report_title or report_title.strip() == '':
            flash('Please enter a report title.', 'danger')
            return redirect(url_for('main.reports_builder'))
        
        if not property_id:
            flash('Please select a property.', 'danger')
            return redirect(url_for('main.reports_builder'))
        
        if not modules or len(modules) == 0:
            flash('Please select at least one module.', 'danger')
            return redirect(url_for('main.reports_builder'))
        
        # Get property details
        property = Property.query.get(property_id)
        if not property:
            flash('Property not found', 'danger')
            return redirect(url_for('main.reports_builder'))
        
        # Safe area calculation
        area = getattr(property, 'area', None) or getattr(property, 'area_sqft', None) or getattr(property, 'size', None) or getattr(property, 'square_feet', None) or 1200
        
        # MODULE-BASED GENERATION
        interior_data = None
        development_data = None
        finance_data = None
        comparison_data = None
        
        if 'interior' in modules:
            interior_data = generate_design_plan(
                'Living Room',
                'Modern',
                'Medium',
                area
            )
        
        if 'development' in modules:
            development_data = calculate_development(
                area,
                2,
                1500,
                property.price / area if area else 5000
            )
        
        if 'finance' in modules:
            finance_data = calculate_financials(property)
        
        if 'comparison' in modules:
            comparison_data = get_similar_properties(property)
        
        # FINAL REPORT DATA
        report_data = {
            'property': property,
            'interior': interior_data,
            'development': development_data,
            'finance': finance_data,
            'comparison': comparison_data
        }
        
        # Generate PDF using enhanced report generator
        from utils import generate_comprehensive_report
        import io
        from reportlab.platypus import SimpleDocTemplate
        from datetime import datetime, timedelta
        
        # Create PDF in memory using BytesIO
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer)
        
        # Generate story content
        story = generate_comprehensive_report(report_data, report_title)
        
        # Build PDF
        doc.build(story)
        
        # Save PDF to file
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        
        reports_dir = os.path.join(BASE_DIR, "static", "reports")
        
        if not os.path.exists(reports_dir):
            os.makedirs(reports_dir)
        
        filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        file_path = os.path.join(reports_dir, filename)
        
        with open(file_path, "wb") as f:
            f.write(buffer.getvalue())
        
        # Debug print to verify file path
        print(f"PDF saved to: {file_path}")
        
        # Save report to database
        import json
        report = Report(
            user_id=session['user_id'],
            property_id=property_id,
            title=report_title,
            modules_selected=json.dumps(modules),
            file_path=f"/static/reports/{filename}"
        )
        db.session.add(report)
        db.session.commit()
        
        flash('Report generated successfully!', 'success')
        return redirect(url_for('main.reports_history'))
        
    except Exception as e:
        print(f"Error generating report: {e}")
        import traceback
        traceback.print_exc()
        flash("Report generation failed. Please try again.", "danger")
        return redirect(url_for('main.reports_builder'))

@main_bp.route('/reports/history')
@login_required
def reports_history():
    """Report history page"""
    reports = Report.query.filter_by(user_id=session['user_id']).order_by(Report.created_at.desc()).all()
    return render_template('reports/history.html', reports=reports)

@main_bp.route('/reports/view/<int:report_id>')
@login_required
def view_report(report_id):
    """View generated report in browser"""
    report = Report.query.get_or_404(report_id)
    
    if report.user_id != session['user_id']:
        flash('Unauthorized access', 'danger')
        return redirect(url_for('main.reports_history'))
    
    try:
        return send_file(report.file_path, mimetype="application/pdf")
    except Exception as e:
        print(f"Error viewing report: {e}")
        flash('Report file not found', 'danger')
        return redirect(url_for('main.reports_history'))

@main_bp.route('/reports/download/<int:report_id>')
@login_required
def download_report(report_id):
    """Download generated report"""
    report = Report.query.get_or_404(report_id)
    
    if report.user_id != session['user_id']:
        flash('Unauthorized access', 'danger')
        return redirect(url_for('main.reports_history'))
    
    try:
        return send_file(report.file_path, as_attachment=True, download_name=f"{report.title}.pdf")
    except Exception as e:
        print(f"Error downloading report: {e}")
        flash('Report file not found', 'danger')
        return redirect(url_for('main.reports_history'))

@main_bp.route('/reports/delete/<int:report_id>', methods=['DELETE'])
@login_required
def delete_report(report_id):
    """Delete generated report"""
    report = Report.query.get_or_404(report_id)
    
    if report.user_id != session['user_id']:
        return jsonify({'success': False, 'message': 'Unauthorized access'})
    
    try:
        # Delete file
        if os.path.exists(report.file_path):
            os.remove(report.file_path)
        
        # Delete database record
        db.session.delete(report)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Report deleted successfully'})
    except Exception as e:
        print(f"Error deleting report: {e}")
        return jsonify({'success': False, 'message': 'Error deleting report'})

# Module PDF Routes
@main_bp.route('/pdf/property/<int:property_id>')
@login_required
def pdf_property(property_id):
    """Generate property analysis PDF"""
    try:
        # Fetch property data
        property = Property.query.get_or_404(property_id)
        
        # Generate PDF
        pdf = generate_property_pdf(property)
        
        if request.args.get('view'):
            return Response(pdf, mimetype='application/pdf')
        
        return send_file(BytesIO(pdf), download_name="property.pdf", as_attachment=True)
            
    except Exception as e:
        print("PDF ERROR:", e)
        return f"PDF Error: {str(e)}", 500

@main_bp.route('/pdf/interior/<int:property_id>')
@login_required
def pdf_interior(property_id):
    """Generate interior design PDF"""
    try:
        # Fetch property data
        property = Property.query.get_or_404(property_id)
        
        # Mock interior design data (in real implementation, this would come from AI service)
        interior_data = {
            'style': 'Modern',
            'materials': 'Wood, Glass, Steel',
            'lighting': 'LED lights with natural light optimization',
            'budget': 500000,
            'room_type': 'Living Room',
            'area': property.area_sqft if property.area_sqft else 300
        }
        
        # Prepare data for PDF generation
        data = {
            'property': property,
            'interior_design': interior_data
        }
        
        # Generate PDF
        pdf = generate_module_report('interior', data)
        
        if request.args.get('view'):
            return Response(pdf, mimetype='application/pdf')
        
        return send_file(BytesIO(pdf), download_name="interior.pdf", as_attachment=True)
            
    except Exception as e:
        print("PDF ERROR:", e)
        return f"PDF Error: {str(e)}", 500

@main_bp.route('/pdf/development/<int:property_id>')
@login_required
def pdf_development(property_id):
    """Generate development feasibility PDF"""
    try:
        # Fetch property data
        property = Property.query.get_or_404(property_id)
        
        # Mock development data (in real implementation, this would come from analysis service)
        price = float(property.price) if property.price else 5000000
        area = float(property.area_sqft) if property.area_sqft else 1500
        
        development_data = {
            'total_build_area': area * 1.5,  # Assume 50% additional buildable area
            'construction_cost': price * 0.4,  # 40% of property value
            'profit': price * 0.2,  # 20% profit margin
            'roi': 25.0,
            'floors_possible': 4,
            'estimated_units': 8,
            'sale_value': price * 1.2,  # 20% appreciation
            'risk_rating': 'Low'
        }
        
        # Prepare data for PDF generation
        data = {
            'property': property,
            'development': development_data
        }
        
        # Generate PDF
        pdf = generate_module_report('development', data)
        
        if request.args.get('view'):
            return Response(pdf, mimetype='application/pdf')
        
        return send_file(BytesIO(pdf), download_name="development.pdf", as_attachment=True)
            
    except Exception as e:
        print("PDF ERROR:", e)
        return f"PDF Error: {str(e)}", 500

@main_bp.route('/pdf/finance/<int:property_id>')
@login_required
def pdf_finance(property_id):
    """Generate finance advisor PDF"""
    try:
        # Fetch property data
        property = Property.query.get_or_404(property_id)
        
        # Mock finance data (in real implementation, this would come from finance service)
        price = float(property.price) if property.price else 5000000
        
        finance_data = {
            'loan_amount': price * 0.8,  # 80% loan
            'emi': price * 0.006,  # Approximate EMI calculation
            'total_investment': price * 0.2,  # 20% down payment
            'expected_returns': price * 1.5,  # 50% return over period
            'period_years': 5,
            'interest_rate': 8.5,
            'tenure_years': 20,
            'risk_level': 'Medium'
        }
        
        # Prepare data for PDF generation
        data = {
            'property': property,
            'finance': finance_data
        }
        
        # Generate PDF
        pdf = generate_module_report('finance', data)
        
        if request.args.get('view'):
            return Response(pdf, mimetype='application/pdf')
        
        return send_file(BytesIO(pdf), download_name="finance.pdf", as_attachment=True)
            
    except Exception as e:
        print("PDF ERROR:", e)
        return f"PDF Error: {str(e)}", 500

@main_bp.route('/pdf/compare')
@login_required
def pdf_compare():
    """Generate property comparison PDF"""
    try:
        # Get comparison parameters from request
        property_ids = request.args.get('properties', '').split(',')
        property_ids = [pid for pid in property_ids if pid.isdigit()]
        
        if len(property_ids) < 2:
            flash('Please select at least 2 properties to compare', 'warning')
            return redirect(url_for('main.properties'))
        
        # Fetch properties
        properties = Property.query.filter(Property.id.in_(property_ids)).all()
        
        if len(properties) < 2:
            flash('Could not find enough properties to compare', 'warning')
            return redirect(url_for('main.properties'))
        
        # Calculate market averages and comparisons
        prices = [float(p.price) for p in properties if p.price]
        areas = [float(p.area_sqft) for p in properties if p.area_sqft]
        
        market_avg_price = sum(prices) / len(prices) if prices else 0
        market_avg_area = sum(areas) / len(areas) if areas else 0
        
        # Create comparison data
        comparison_data = {
            'market_avg_price': market_avg_price,
            'price_diff_percent': ((prices[0] - market_avg_price) / market_avg_price * 100) if market_avg_price > 0 else 0,
            'area_diff_percent': ((areas[0] - market_avg_area) / market_avg_area * 100) if market_avg_area > 0 else 0,
            'value_rating': 'Good' if prices[0] < market_avg_price else 'Fair',
            'market_position': 'Below Average' if prices[0] < market_avg_price else 'Above Average',
            'recommendation': 'Buy' if prices[0] < market_avg_price else 'Hold',
            'comparable_properties': [
                {
                    'title': p.title or f'Property {p.id}',
                    'price': float(p.price) if p.price else 0
                } for p in properties[1:4]  # Limit to 3 comparable properties
            ]
        }
        
        # Prepare data for PDF generation
        data = {
            'property': properties[0],  # Main property
            'comparison': comparison_data
        }
        
        # Generate PDF
        pdf = generate_module_report('comparison', data)
        
        if request.args.get('view'):
            return Response(pdf, mimetype='application/pdf')
        
        return send_file(BytesIO(pdf), download_name="comparison.pdf", as_attachment=True)
            
    except Exception as e:
        print("PDF ERROR:", e)
        return f"PDF Error: {str(e)}", 500

# Additional PDF Routes for Session-based Data
@main_bp.route('/pdf/interior')
@login_required
def pdf_interior_session():
    """Generate interior design PDF from session data"""
    try:
        from utils import generate_interior_pdf
        from flask import Response
        from io import BytesIO
        
        pdf = generate_interior_pdf(session.get('interior_data', {}))
        
        if request.args.get('view'):
            return Response(pdf, mimetype='application/pdf')
        
        return send_file(BytesIO(pdf), download_name="interior.pdf", as_attachment=True)
            
    except Exception as e:
        print(f"Error generating interior PDF from session: {e}")
        flash('Error generating interior design report', 'danger')
        return redirect(request.referrer or url_for('main.home'))

@main_bp.route('/pdf/development')
@login_required
def pdf_development_session():
    """Generate development feasibility PDF from session data"""
    try:
        from utils import generate_development_pdf
        from flask import Response
        from io import BytesIO
        
        pdf = generate_development_pdf(session.get('development_data', {}))
        
        if request.args.get('view'):
            return Response(pdf, mimetype='application/pdf')
        
        return send_file(BytesIO(pdf), download_name="development.pdf", as_attachment=True)
            
    except Exception as e:
        print(f"Error generating development PDF from session: {e}")
        flash('Error generating development feasibility report', 'danger')
        return redirect(request.referrer or url_for('main.home'))

@main_bp.route('/pdf/finance')
@login_required
def pdf_finance_session():
    """Generate finance advisor PDF from session data"""
    try:
        from utils import generate_finance_pdf
        from flask import Response
        from io import BytesIO
        
        pdf = generate_finance_pdf(session.get('finance_data', {}))
        
        if request.args.get('view'):
            return Response(pdf, mimetype='application/pdf')
        
        return send_file(BytesIO(pdf), download_name="finance.pdf", as_attachment=True)
            
    except Exception as e:
        print(f"Error generating finance PDF from session: {e}")
        flash('Error generating finance advisor report', 'danger')
        return redirect(request.referrer or url_for('main.home'))

@main_bp.route('/pdf/compare')
@login_required
def pdf_compare_session():
    """Generate property comparison PDF from session data"""
    try:
        from utils import generate_compare_pdf
        from flask import Response
        from io import BytesIO
        
        pdf = generate_compare_pdf(session.get('compare_data', []))
        
        if request.args.get('view'):
            return Response(pdf, mimetype='application/pdf')
        
        return send_file(BytesIO(pdf), download_name="comparison.pdf", as_attachment=True)
            
    except Exception as e:
        print(f"Error generating comparison PDF from session: {e}")
        flash('Error generating property comparison report', 'danger')
        return redirect(request.referrer or url_for('main.home'))

# Blog Routes (PUBLIC)
@main_bp.route('/blog')
def blog_listing():
    """Blog listing page with search and filters"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    category = request.args.get('category', '')
    
    # Get published posts
    query = BlogPost.query.filter_by(status='published')
    
    # Apply search filter
    if search:
        query = query.filter(
            db.or_(
                BlogPost.title.contains(search),
                BlogPost.content.contains(search),
                BlogPost.excerpt.contains(search)
            )
        )
    
    # Apply category filter
    if category:
        query = query.filter(BlogPost.category == category)
    
    # Order by published date
    query = query.order_by(BlogPost.published_at.desc())
    
    # Pagination
    posts_per_page = 6
    total_posts = query.count()
    posts = query.offset((page - 1) * posts_per_page).limit(posts_per_page).all()
    
    # Get all categories for filter
    categories = db.session.query(BlogPost.category).filter_by(status='published').distinct().all()
    categories = [cat[0] for cat in categories]
    
    # Get recent posts for sidebar
    recent_posts = BlogPost.query.filter_by(status='published').order_by(BlogPost.published_at.desc()).limit(3).all()
    
    # Get featured post
    featured_post = BlogPost.query.filter_by(status='published', featured=True).first()
    
    return render_template('blog/listing.html', 
                         posts=posts, 
                         categories=categories,
                         recent_posts=recent_posts,
                         featured_post=featured_post,
                         search=search,
                         current_category=category,
                         page=page,
                         total_pages=(total_posts + posts_per_page - 1) // posts_per_page)

@main_bp.route('/blog/<slug>')
def blog_detail(slug):
    """Blog detail page"""
    post = BlogPost.query.filter_by(slug=slug, status='published').first_or_404()
    
    # Increment view count
    post.views_count += 1
    db.session.commit()
    
    # Get related posts by category
    related_posts = BlogPost.query.filter(
        BlogPost.category == post.category,
        BlogPost.id != post.id,
        BlogPost.status == 'published'
    ).limit(3).all()
    
    # Get previous and next posts
    prev_post = BlogPost.query.filter(
        BlogPost.published_at != None,
        BlogPost.status == 'published',
        BlogPost.id != post.id
    ).order_by(BlogPost.published_at.desc()).first()
    
    next_post = BlogPost.query.filter(
        BlogPost.published_at != None,
        BlogPost.status == 'published',
        BlogPost.id != post.id
    ).order_by(BlogPost.published_at.asc()).first()
    
    return render_template('blog/detail.html', 
                         post=post, 
                         related_posts=related_posts,
                         prev_post=prev_post,
                         next_post=next_post)

# Blog Management Routes (PRIVATE)
@main_bp.route('/dashboard/blog')
@login_required
def blog_manage():
    """Blog management page for admin"""
    posts = BlogPost.query.order_by(BlogPost.created_at.desc()).all()
    return render_template('blog/manage.html', posts=posts)

@main_bp.route('/dashboard/blog/create', methods=['GET', 'POST'])
@login_required
def blog_create():
    """Create new blog post"""
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        slug = request.form.get('slug', '').strip()
        excerpt = request.form.get('excerpt', '').strip()
        content = request.form.get('content', '').strip()
        featured_image = request.form.get('featured_image', '').strip()
        category = request.form.get('category', '').strip()
        tags = request.form.get('tags', '').strip()
        author_name = request.form.get('author_name', '').strip()
        status = request.form.get('status', 'draft')
        meta_title = request.form.get('meta_title', '').strip()
        meta_description = request.form.get('meta_description', '').strip()
        featured = request.form.get('featured') == 'on'
        
        # Validation
        if not title or not content:
            flash('Title and content are required.', 'danger')
            return render_template('blog/create.html')
        
        # Auto-generate slug if not provided
        if not slug:
            import re
            slug = re.sub(r'[^a-zA-Z0-9\s-]', '', title)
            slug = re.sub(r'[-\s]+', '-', slug).lower().strip('-')
        
        # Create new blog post
        post = BlogPost(
            title=title,
            slug=slug,
            content=content,
            excerpt=excerpt or content[:200] + '...',
            featured_image=featured_image,
            category=category or 'Uncategorized',
            tags=tags,
            author_name=author_name or 'UrbanEstate AI',
            status=status,
            meta_title=meta_title,
            meta_description=meta_description,
            featured=featured,
            published_at=datetime.utcnow() if status == 'published' else None
        )
        
        db.session.add(post)
        db.session.commit()
        
        flash('Blog post created successfully!', 'success')
        return redirect(url_for('main.blog_manage'))
    
    return render_template('blog/create.html')

@main_bp.route('/dashboard/blog/edit/<int:post_id>', methods=['GET', 'POST'])
@login_required
def blog_edit(post_id):
    """Edit blog post"""
    post = BlogPost.query.get_or_404(post_id)
    
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        slug = request.form.get('slug', '').strip()
        excerpt = request.form.get('excerpt', '').strip()
        content = request.form.get('content', '').strip()
        featured_image = request.form.get('featured_image', '').strip()
        category = request.form.get('category', '').strip()
        tags = request.form.get('tags', '').strip()
        author_name = request.form.get('author_name', '').strip()
        status = request.form.get('status', 'draft')
        meta_title = request.form.get('meta_title', '').strip()
        meta_description = request.form.get('meta_description', '').strip()
        featured = request.form.get('featured') == 'on'
        
        # Validation
        if not title or not content:
            flash('Title and content are required.', 'danger')
            return render_template('blog/edit.html', post=post)
        
        # Update post
        post.title = title
        post.slug = slug
        post.content = content
        post.excerpt = excerpt or content[:200] + '...'
        post.featured_image = featured_image
        post.category = category or 'Uncategorized'
        post.tags = tags
        post.author_name = author_name or 'UrbanEstate AI'
        post.status = status
        post.meta_title = meta_title
        post.meta_description = meta_description
        post.featured = featured
        post.updated_at = datetime.utcnow()
        
        # Set published_at if changing status to published
        if status == 'published' and not post.published_at:
            post.published_at = datetime.utcnow()
        elif status == 'draft':
            post.published_at = None
        
        db.session.commit()
        
        flash('Blog post updated successfully!', 'success')
        return redirect(url_for('main.blog_manage'))
    
    return render_template('blog/edit.html', post=post)

@main_bp.route('/dashboard/blog/delete/<int:post_id>', methods=['POST'])
@login_required
def blog_delete(post_id):
    """Delete blog post"""
    post = BlogPost.query.get_or_404(post_id)
    
    db.session.delete(post)
    db.session.commit()
    
    flash('Blog post deleted successfully!', 'success')
    return redirect(url_for('main.blog_manage'))

@main_bp.route('/dashboard/blog/toggle-status/<int:post_id>')
@login_required
def blog_toggle_status(post_id):
    """Toggle post status between draft and published"""
    post = BlogPost.query.get_or_404(post_id)
    
    if post.status == 'draft':
        post.status = 'published'
        post.published_at = datetime.utcnow()
    else:
        post.status = 'draft'
        post.published_at = None
    
    db.session.commit()
    
    flash(f'Post status changed to {post.status}!', 'success')
    return redirect(url_for('main.blog_manage'))

# Feedback Routes
@main_bp.route('/feedback', methods=['GET', 'POST'])
def feedback_form():
    """Feedback form page"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        rating = request.form.get('rating', type=int)
        message = request.form.get('message', '').strip()
        
        # Validation
        if not name or not email or not rating or not message:
            flash('Please fill in all required fields.', 'danger')
            return render_template('feedback/form.html')
        
        if rating < 1 or rating > 5:
            flash('Rating must be between 1 and 5.', 'danger')
            return render_template('feedback/form.html')
        
        # Create new feedback
        feedback = Feedback(
            name=name,
            email=email,
            rating=rating,
            message=message
        )
        
        db.session.add(feedback)
        db.session.commit()
        
        flash('Thank you for your feedback! We appreciate your input.', 'success')
        return redirect(url_for('main.feedback_form'))
    
    return render_template('feedback/form.html')

@main_bp.route('/feedback/list')
@login_required
def feedback_list():
    """Feedback list page for admin"""
    feedback_list = Feedback.query.order_by(Feedback.created_at.desc()).all()
    return render_template('feedback/list.html', feedback_list=feedback_list)

@main_bp.route('/feedback/delete/<int:feedback_id>', methods=['POST'])
@login_required
def feedback_delete(feedback_id):
    """Delete feedback"""
    feedback = Feedback.query.get_or_404(feedback_id)
    
    db.session.delete(feedback)
    db.session.commit()
    
    flash('Feedback deleted successfully!', 'success')
    return redirect(url_for('main.feedback_list'))

# Contact Routes
@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact form page"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        subject = request.form.get('subject', '').strip()
        message = request.form.get('message', '').strip()
        
        # Validation
        if not name or not email or not subject or not message:
            flash('Please fill in all required fields.', 'danger')
            return render_template('contact.html')
        
        # Create new contact
        contact = Contact(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        
        db.session.add(contact)
        db.session.commit()
        
        flash('Message sent successfully! We\'ll get back to you soon.', 'success')
        return redirect(url_for('main.contact'))
    
    return render_template('contact.html')

@main_bp.route('/contact/list')
@login_required
def contact_list():
    """Contact list page for admin"""
    contacts = Contact.query.order_by(Contact.created_at.desc()).all()
    return render_template('contact/list.html', contacts=contacts)

@main_bp.route('/contact/delete/<int:contact_id>', methods=['POST'])
@login_required
def contact_delete(contact_id):
    """Delete contact message"""
    contact = Contact.query.get_or_404(contact_id)
    
    db.session.delete(contact)
    db.session.commit()
    
    flash('Contact message deleted successfully!', 'success')
    return redirect(url_for('main.contact_list'))

@main_bp.route('/contact/reply/<int:contact_id>', methods=['GET', 'POST'])
@login_required
def contact_reply(contact_id):
    """Reply to contact message"""
    contact = Contact.query.get_or_404(contact_id)
    
    if request.method == 'POST':
        reply = request.form.get('reply', '').strip()
        status = request.form.get('status', 'New')
        
        contact.reply = reply
        contact.status = status
        db.session.commit()
        
        flash('Reply saved successfully!', 'success')
        return redirect(url_for('main.contact_list'))
    
    return render_template('contact/reply.html', contact=contact)

# Additional routes for navbar modules
@main_bp.route('/facilities')
@login_required
def facilities():
    """Display facilities and amenities - similar to localities module"""
    facilities = [
        {"name": "Gym", "icon": "fa-dumbbell"},
        {"name": "Swimming Pool", "icon": "fa-water"},
        {"name": "Parking", "icon": "fa-car"},
        {"name": "Security", "icon": "fa-shield-alt"},
        {"name": "Garden", "icon": "fa-tree"},
        {"name": "Lift", "icon": "fa-elevator"},
        {"name": "Clubhouse", "icon": "fa-building"},
    ]
    return render_template('facilities.html', facilities=facilities)

@main_bp.route('/facility/<name>')
@login_required
def facility_detail(name):
    """Facility details page - similar to locality details"""
    facility_data = {
        "Gym": {
            "description": "Modern fitness center with state-of-the-art equipment",
            "properties": Property.query.filter_by(status='Available').limit(5).all()
        },
        "Swimming Pool": {
            "description": "Temperature controlled swimming pool with safety features",
            "properties": Property.query.filter_by(status='Available').limit(5).all()
        },
        "Parking": {
            "description": "Secure parking spaces with 24/7 surveillance",
            "properties": Property.query.filter_by(status='Available').limit(5).all()
        },
        "Security": {
            "description": "Advanced security systems with trained personnel",
            "properties": Property.query.filter_by(status='Available').limit(5).all()
        },
        "Garden": {
            "description": "Beautifully landscaped gardens with walking paths",
            "properties": Property.query.filter_by(status='Available').limit(5).all()
        },
        "Lift": {
            "description": "Modern elevator systems for all floors",
            "properties": Property.query.filter_by(status='Available').limit(5).all()
        },
        "Clubhouse": {
            "description": "Premium clubhouse with recreational facilities",
            "properties": Property.query.filter_by(status='Available').limit(5).all()
        }
    }
    
    facility = facility_data.get(name, {
        "description": "Premium facility available in our properties",
        "properties": Property.query.filter_by(status='Available').limit(5).all()
    })
    
    return render_template(
        'facility_detail.html',
        facility_name=name,
        facility=facility
    )

@main_bp.route('/analytics')
@login_required
def analytics():
    """Analytics dashboard"""
    return render_template('analytics.html')

# Role-specific property and inquiry routes
@main_bp.route('/seller/properties')
@login_required
@role_required('Seller')
def seller_properties():
    """Seller property management page"""
    user_id = session.get('user_id')
    my_properties = Property.query.filter_by(listed_by_user_id=user_id).all()
    
    return render_template('seller/properties.html', my_properties=my_properties)

@main_bp.route('/seller/inquiries')
@login_required
@role_required('Seller')
def seller_inquiries_page():
    """Seller inquiry management page"""
    user_id = session.get('user_id')
    inquiries = Inquiry.query.join(Property).filter(Property.listed_by_user_id == user_id).order_by(Inquiry.created_at.desc()).all()
    my_properties = Property.query.filter_by(listed_by_user_id=user_id).all()
    
    return render_template('seller/inquiries.html', inquiries=inquiries, my_properties=my_properties, total_inquiries=len(inquiries))

@main_bp.route('/agent/properties')
@login_required
@role_required('Agent')
def agent_properties():
    """Agent property management page"""
    user_id = session.get('user_id')
    my_properties = Property.query.filter_by(listed_by_user_id=user_id).all()
    
    # Safety check
    my_properties = my_properties if isinstance(my_properties, list) else []
    
    return render_template('agent/properties.html', my_properties=my_properties)

@main_bp.route('/agent/clients')
@login_required
@role_required('Agent')
def agent_clients():
    """Agent client management page"""
    user_id = session.get('user_id')
    clients = Inquiry.query.join(Property).filter(Property.listed_by_user_id == user_id).all()
    
    # Safety check
    clients = clients if isinstance(clients, list) else []
    
    return render_template('agent/clients.html', clients=clients)
