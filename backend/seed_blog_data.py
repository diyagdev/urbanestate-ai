#!/usr/bin/env python3
"""
Blog seed data script for UrbanEstate AI
Creates realistic sample blog posts for testing and demonstration
"""

from datetime import datetime, timedelta
import sys
import os

# Add the parent directory to the path so we can import from the app
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from models import db, BlogPost

def create_blog_seed_data():
    """Create sample blog posts"""
    app = create_app()
    
    with app.app_context():
        # Clear existing blog posts
        BlogPost.query.delete()
        db.session.commit()
        
        # Sample blog posts data
        blog_posts = [
            {
                "title": "Complete Guide to Buying Your First Home in Mumbai",
                "slug": "complete-guide-buying-first-home-mumbai",
                "excerpt": "Everything you need to know about purchasing your first property in Mumbai's competitive real estate market.",
                "content": """<h2>Introduction</h2>
<p>Buying your first home in Mumbai can be both exciting and overwhelming. With property prices soaring and complex legal procedures, it's essential to be well-prepared. This comprehensive guide will walk you through every step of the home-buying process in Mumbai.</p>

<h2>Financial Preparation</h2>
<p>Before you start property hunting, it's crucial to get your finances in order. Here's what you need to consider:</p>
<ul>
<li><strong>Down Payment:</strong> Typically 20% of the property value</li>
<li><strong>Home Loan Eligibility:</strong> Check your CIBIL score and calculate EMI capacity</li>
<li><strong>Additional Costs:</strong> Stamp duty, registration fees, GST, and maintenance charges</li>
<li><strong>Emergency Fund:</strong> Keep 3-6 months of EMI payments aside</li>
</ul>

<h2>Location Research</h2>
<p>Mumbai offers diverse neighborhoods, each with its unique advantages:</p>
<ul>
<li><strong>South Mumbai:</strong> Premium locations with high property rates but excellent connectivity</li>
<li><strong>Western Suburbs:</strong> Good balance of affordability and amenities</li>
<li><strong>Central Mumbai:</strong> Emerging areas with growth potential</li>
<li><strong>Navi Mumbai:</strong> Planned infrastructure with relatively lower prices</li>
</ul>

<h2>Legal Due Diligence</h2>
<p>Never skip the legal verification process:</p>
<ul>
<li>Verify property title and ownership documents</li>
<li>Check for encumbrances and pending litigations</li>
<li>Ensure all approvals from municipal authorities are in place</li>
<li>Verify occupancy certificate and completion certificate</li>
</ul>

<h2>Conclusion</h2>
<p>Buying your first home in Mumbai requires careful planning and research. Take your time, do thorough due diligence, and don't hesitate to seek professional help when needed.</p>""",
                "featured_image": "https://images.unsplash.com/photo-1560518883-ce09059eeffa?w=800",
                "category": "Home Buying",
                "tags": "first-time-buyer, mumbai, home-loan, property-investment",
                "author_name": "Priya Sharma",
                "status": "published",
                "meta_title": "Complete Guide to Buying Your First Home in Mumbai | UrbanEstate AI",
                "meta_description": "Everything you need to know about purchasing your first property in Mumbai's competitive real estate market.",
                "featured": True,
                "views_count": 1250,
                "published_at": datetime.utcnow() - timedelta(days=30)
            },
            {
                "title": "Real Estate Investment Strategies for 2024",
                "slug": "real-estate-investment-strategies-2024",
                "excerpt": "Top investment strategies and market trends to maximize your real estate returns in 2024.",
                "content": """<h2>Investment Landscape in 2024</h2>
<p>The real estate market in 2024 presents unique opportunities and challenges. Understanding current trends is crucial for making informed investment decisions.</p>

<h2>Strategy 1: Emerging Markets</h2>
<p>Focus on developing areas with high growth potential:</p>
<ul>
<li>Tier-2 and Tier-3 cities showing rapid development</li>
<li>Areas near upcoming infrastructure projects</li>
<li>Locations with improving connectivity</li>
</ul>

<h2>Strategy 2: Rental Yield Optimization</h2>
<p>Maximize rental income through strategic property selection:</p>
<ul>
<li>Properties near IT hubs and educational institutions</li>
<li>Commercial spaces in business districts</li>
<li>Co-living spaces in metro cities</li>
</ul>

<h2>Strategy 3: Long-term Appreciation</h2>
<p>Focus on areas with strong appreciation potential:</p>
<ul>
<li>Government-approved smart cities</li>
<li>Areas with planned metro connectivity</li>
<li>Locations near major employment centers</li>
</ul>

<h2>Risk Management</h2>
<p>Essential risk mitigation strategies:</p>
<ul>
<li>Diversify across different property types</li>
<li>Maintain adequate liquidity reserves</li>
<li>Regular market research and analysis</li>
</ul>""",
                "featured_image": "https://images.unsplash.com/photo-1560518883-ce09059eeffa?w=800",
                "category": "Investment",
                "tags": "investment, roi, rental-yield, market-trends",
                "author_name": "Rajesh Kumar",
                "status": "published",
                "meta_title": "Real Estate Investment Strategies for 2024 | UrbanEstate AI",
                "meta_description": "Top investment strategies and market trends to maximize your real estate returns in 2024.",
                "featured": True,
                "views_count": 890,
                "published_at": datetime.utcnow() - timedelta(days=25)
            },
            {
                "title": "Bangalore Real Estate Market Analysis 2024",
                "slug": "bangalore-real-estate-market-analysis-2024",
                "excerpt": "Comprehensive analysis of Bangalore's property market trends, prices, and investment opportunities.",
                "content": """<h2>Market Overview</h2>
<p>Bangalore's real estate market continues to be one of India's most dynamic, driven by IT industry growth and infrastructure development.</p>

<h2>Price Trends</h2>
<p>Current market analysis shows:</p>
<ul>
<li>Average price appreciation of 8-12% annually</li>
<li>High demand in East and North Bangalore</li>
<li>Stable prices in established areas</li>
</ul>

<h2>Hot Investment Locations</h2>
<p>Top areas to consider in Bangalore:</p>
<ul>
<li><strong>Whitefield:</strong> IT hub with excellent rental demand</li>
<li><strong>Electronic City:</strong> Growing commercial and residential market</li>
<li><strong>Yelahanka:</strong> Emerging area with good infrastructure</li>
<li><strong>Sarjapur:</strong> Proximity to IT parks and good connectivity</li>
</ul>

<h2>Future Outlook</h2>
<p>Market predictions for the next 2-3 years:</p>
<ul>
<li>Continued demand from IT sector</li>
<li>Infrastructure improvements driving growth</li>
<li>Focus on affordable housing segment</li>
</ul>""",
                "featured_image": "https://images.unsplash.com/photo-1581090700227-1e8a6d1d5d2d?w=800",
                "category": "Market Trends",
                "tags": "bangalore, market-analysis, price-trends, investment",
                "author_name": "Anita Desai",
                "status": "published",
                "meta_title": "Bangalore Real Estate Market Analysis 2024 | UrbanEstate AI",
                "meta_description": "Comprehensive analysis of Bangalore's property market trends, prices, and investment opportunities.",
                "featured": False,
                "views_count": 650,
                "published_at": datetime.utcnow() - timedelta(days=20)
            },
            {
                "title": "Home Loan Tax Benefits Explained",
                "slug": "home-loan-tax-benefits-explained",
                "excerpt": "Complete guide to tax deductions and benefits available on home loans under Indian tax laws.",
                "content": """<h2>Section 80C Deductions</h2>
<p>Principal repayment of home loan is eligible for deduction under Section 80C:</p>
<ul>
<li>Maximum deduction: ₹1.5 lakh per annum</li>
<li>Includes both principal and stamp duty</li>
<li>Available for self-occupied and let-out properties</li>
</ul>

<h2>Section 24(b) Interest Deduction</h2>
<p>Interest paid on home loan is deductible under Section 24(b):</p>
<ul>
<li>Self-occupied property: ₹2 lakh maximum</li>
<li>Let-out property: No upper limit</li>
<li>Available for both under-construction and completed properties</li>
</ul>

<h2>Section 80EE Additional Benefits</h2>
<p>First-time homebuyers can claim additional deduction:</p>
<ul>
<li>Extra ₹50,000 deduction on interest</li>
<li>Available for loans up to ₹35 lakh</li>
<li>Property value should not exceed ₹50 lakh</li>
</ul>

<h2>Important Considerations</h2>
<ul>
<li>Deductions available only after possession</li>
<li>Co-borrowers can claim proportionate benefits</li>
<li>Proper documentation is essential</li>
</ul>""",
                "featured_image": "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=800",
                "category": "Finance",
                "tags": "tax-benefits, home-loan, section-80c, section-24",
                "author_name": "Sanjay Mehta",
                "status": "published",
                "meta_title": "Home Loan Tax Benefits Explained | UrbanEstate AI",
                "meta_description": "Complete guide to tax deductions and benefits available on home loans under Indian tax laws.",
                "featured": False,
                "views_count": 420,
                "published_at": datetime.utcnow() - timedelta(days=15)
            },
            {
                "title": "Modern Interior Design Ideas for Small Apartments",
                "slug": "modern-interior-design-ideas-small-apartments",
                "excerpt": "Creative and practical interior design solutions to maximize space in small apartments.",
                "content": """<h2>Space Optimization Techniques</h2>
<p>Small apartments require smart design solutions to make the most of available space.</p>

<h2>Multi-functional Furniture</h2>
<p>Invest in furniture that serves multiple purposes:</p>
<ul>
<li>Sofa-cum-beds for living rooms</li>
<li>Extendable dining tables</li>
<li>Wall-mounted desks</li>
<li>Storage ottomans</li>
</ul>

<h2>Color Schemes</h2>
<p>Right colors can make spaces appear larger:</p>
<ul>
<li>Light colors for walls and ceilings</li>
<li>Mirrors to create illusion of space</li>
<li>Monochromatic color schemes</li>
<li>Accent walls for depth</li>
</ul>

<h2>Storage Solutions</h2>
<p>Creative storage ideas for small spaces:</p>
<ul>
<li>Vertical shelving units</li>
<li>Under-bed storage drawers</li>
<li>Wall-mounted cabinets</li>
<li>Foldable furniture</li>
</ul>

<h2>Lighting Design</h2>
<p>Proper lighting can transform small spaces:</p>
<ul>
<li>Natural light maximization</li>
<li>Layered lighting approach</li>
<li>Recessed lighting</li>
<li>Smart lighting solutions</li>
</ul>""",
                "featured_image": "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=800",
                "category": "Interior Design",
                "tags": "interior-design, small-spaces, storage, furniture",
                "author_name": "Kavita Reddy",
                "status": "published",
                "meta_title": "Modern Interior Design Ideas for Small Apartments | UrbanEstate AI",
                "meta_description": "Creative and practical interior design solutions to maximize space in small apartments.",
                "featured": False,
                "views_count": 380,
                "published_at": datetime.utcnow() - timedelta(days=10)
            },
            {
                "title": "Pune Infrastructure Development Impact on Real Estate",
                "slug": "pune-infrastructure-development-real-estate-impact",
                "excerpt": "How upcoming infrastructure projects are transforming Pune's real estate landscape.",
                "content": """<h2>Major Infrastructure Projects</h2>
<p>Pune is witnessing significant infrastructure development that's impacting real estate values.</p>

<h2>Metro Rail Expansion</h2>
<p>The Pune Metro project is a game-changer:</p>
<ul>
<li>Improved connectivity across the city</li>
<li>Increased property values near metro stations</li>
<li>Reduced traffic congestion</li>
<li>Better public transport options</li>
</ul>

<h2>Highway Development</h2>
<p>New highway projects improving connectivity:</p>
<ul>
<li>Pune-Mumbai Expressway improvements</li>
<li>Ring road development</li>
<li>Better connectivity to satellite towns</li>
</ul>

<h2>IT Park Developments</h2>
<p>New IT parks driving demand:</p>
<ul>
<li>Hinjewadi expansion</li>
<li>Kharadi IT corridor</li>
<li>Magarpatta city developments</li>
</ul>

<h2>Investment Opportunities</h2>
<p>Best areas to invest based on infrastructure:</p>
<ul>
<li>Areas near upcoming metro stations</li>
<li>Locations along new highways</li>
<li>Satellite towns with improved connectivity</li>
</ul>""",
                "featured_image": "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=800",
                "category": "Development",
                "tags": "pune, infrastructure, metro, real-estate-development",
                "author_name": "Vikram Patil",
                "status": "published",
                "meta_title": "Pune Infrastructure Development Impact on Real Estate | UrbanEstate AI",
                "meta_description": "How upcoming infrastructure projects are transforming Pune's real estate landscape.",
                "featured": False,
                "views_count": 290,
                "published_at": datetime.utcnow() - timedelta(days=5)
            },
            {
                "title": "Renting vs Buying: Making the Right Decision",
                "slug": "renting-vs-buying-right-decision",
                "excerpt": "Comprehensive analysis to help you decide between renting and buying a property.",
                "content": """<h2>Financial Considerations</h2>
<p>Both renting and buying have their financial advantages and disadvantages.</p>

<h2>When to Rent</h2>
<p>Consider renting if:</p>
<ul>
<li>You're planning to move within 2-3 years</li>
<li>You have limited savings for down payment</li>
<li>You want flexibility in location</li>
<li>You're not ready for maintenance responsibilities</li>
<li>You prefer investing in other assets</li>
</ul>

<h2>When to Buy</h2>
<p>Consider buying if:</p>
<li>You plan to stay for 5+ years</li>
<li>You have stable income and savings</li>
<li>You want to build equity</li>
<li>You prefer stability and control</li>
<li>You're ready for maintenance responsibilities</li>
</ul>

<h2>Cost Comparison</h2>
<p>Factor in all costs when comparing:</p>
<ul>
<li>Rent: Monthly rent, security deposit, broker fees</li>
<li>Buy: Down payment, EMI, maintenance, property taxes</li>
</ul>

<h2>Market Analysis</h2>
<p>Current market conditions to consider:</p>
<ul>
<li>Property price trends in your area</li>
<li>Rental yield calculations</li>
<li>Interest rate environment</li>
<li>Job stability and income growth prospects</li>
</ul>""",
                "featured_image": "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=800",
                "category": "Tips",
                "tags": "renting, buying, decision-making, financial-planning",
                "author_name": "Neha Gupta",
                "status": "published",
                "meta_title": "Renting vs Buying: Making the Right Decision | UrbanEstate AI",
                "meta_description": "Comprehensive analysis to help you decide between renting and buying a property.",
                "featured": False,
                "views_count": 180,
                "published_at": datetime.utcnow() - timedelta(days=2)
            },
            {
                "title": "Smart Home Technology Trends in Real Estate",
                "slug": "smart-home-technology-trends-real-estate",
                "excerpt": "How smart home technology is transforming the real estate market and property values.",
                "content": """<h2>Smart Home Revolution</h2>
<p>Smart home technology is becoming a standard feature in modern real estate developments.</p>

<h2>Essential Smart Features</h2>
<p>Must-have smart home features:</p>
<ul>
<li>Smart lighting systems</li>
<li>Automated climate control</li>
<li>Security systems with remote monitoring</li>
<li>Smart locks and access control</li>
<li>Energy management systems</li>
</ul>

<h2>Impact on Property Values</h2>
<p>How smart features affect property prices:</p>
<ul>
<li>Premium pricing for smart homes</li>
<li>Higher rental demand</li>
<li>Better resale value</li>
<li>Attractive to tech-savvy buyers</li>
</ul>

<h2>Integration Challenges</h2>
<p>Common implementation issues:</p>
<ul>
<li>Compatibility between devices</li>
<li>Network security concerns</li>
<li>Maintenance and support</li>
<li>User adoption and training</li>
</ul>

<h2>Future Trends</h2>
<p>Emerging smart home technologies:</p>
<ul>
<li>AI-powered home automation</li>
<li>Voice-controlled systems</li>
<li>Energy optimization algorithms</li>
<li>Predictive maintenance systems</li>
</ul>""",
                "featured_image": "https://images.unsplash.com/photo-1581090700227-1e8a6d1d5d2d?w=800",
                "category": "Technology",
                "tags": "smart-home, technology, automation, property-value",
                "author_name": "Rohit Verma",
                "status": "published",
                "meta_title": "Smart Home Technology Trends in Real Estate | UrbanEstate AI",
                "meta_description": "How smart home technology is transforming the real estate market and property values.",
                "featured": False,
                "views_count": 95,
                "published_at": datetime.utcnow()
            }
        ]
        
        # Create blog posts
        for post_data in blog_posts:
            post = BlogPost(**post_data)
            db.session.add(post)
        
        db.session.commit()
        print(f"Created {len(blog_posts)} blog posts successfully!")

if __name__ == "__main__":
    create_blog_seed_data()
