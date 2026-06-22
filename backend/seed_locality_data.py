#!/usr/bin/env python3
"""
Seed script for LocalityInsight data
Run this script to populate the database with sample locality intelligence data
"""

from app import create_app
from models import db, LocalityInsight

def seed_locality_data():
    """Seed sample locality intelligence data"""
    app = create_app()
    
    with app.app_context():
        # Clear existing data
        LocalityInsight.query.delete()
        
        # Sample data for major Indian cities
        sample_data = [
            {
                'city': 'Nagpur',
                'area': 'Sadar',
                'price_trend_3yr': 12.5,
                'investment_score': 8.2,
                'rental_yield': 3.5,
                'schools_nearby': 12,
                'hospitals_nearby': 5,
                'malls_nearby': 3,
                'metro_distance': '1.2 km',
                'growth_summary': 'Strong growth due to infrastructure development and proximity to commercial hubs. Excellent connectivity and upcoming metro projects.'
            },
            {
                'city': 'Nagpur',
                'area': 'Civil Lines',
                'price_trend_3yr': 10.8,
                'investment_score': 7.8,
                'rental_yield': 3.2,
                'schools_nearby': 8,
                'hospitals_nearby': 4,
                'malls_nearby': 2,
                'metro_distance': '2.5 km',
                'growth_summary': 'Steady appreciation with good rental demand. Well-established residential area with excellent civic amenities.'
            },
            {
                'city': 'Mumbai',
                'area': 'Bandra',
                'price_trend_3yr': 15.3,
                'investment_score': 9.1,
                'rental_yield': 2.8,
                'schools_nearby': 15,
                'hospitals_nearby': 8,
                'malls_nearby': 6,
                'metro_distance': '0.5 km',
                'growth_summary': 'Premium location with excellent connectivity. High demand from both investors and end-users. Strong rental market.'
            },
            {
                'city': 'Mumbai',
                'area': 'Andheri',
                'price_trend_3yr': 13.7,
                'investment_score': 8.5,
                'rental_yield': 3.1,
                'schools_nearby': 10,
                'hospitals_nearby': 6,
                'malls_nearby': 4,
                'metro_distance': '0.8 km',
                'growth_summary': 'Well-connected suburb with commercial and residential development. Good infrastructure and social amenities.'
            },
            {
                'city': 'Delhi',
                'area': 'South Delhi',
                'price_trend_3yr': 11.2,
                'investment_score': 8.8,
                'rental_yield': 2.9,
                'schools_nearby': 18,
                'hospitals_nearby': 7,
                'malls_nearby': 5,
                'metro_distance': '1.0 km',
                'growth_summary': 'Prime residential location with excellent schools and hospitals. Strong infrastructure and connectivity.'
            },
            {
                'city': 'Delhi',
                'area': 'Gurgaon',
                'price_trend_3yr': 14.6,
                'investment_score': 8.9,
                'rental_yield': 3.3,
                'schools_nearby': 12,
                'hospitals_nearby': 5,
                'malls_nearby': 7,
                'metro_distance': '1.5 km',
                'growth_summary': 'Corporate hub with high rental demand. Excellent infrastructure and planned development. Strong appreciation potential.'
            },
            {
                'city': 'Bangalore',
                'area': 'Whitefield',
                'price_trend_3yr': 16.2,
                'investment_score': 9.0,
                'rental_yield': 3.4,
                'schools_nearby': 14,
                'hospitals_nearby': 6,
                'malls_nearby': 5,
                'metro_distance': '2.0 km',
                'growth_summary': 'IT hub with strong rental demand from professionals. Excellent infrastructure and connectivity to major employment centers.'
            },
            {
                'city': 'Bangalore',
                'area': 'Indiranagar',
                'price_trend_3yr': 13.4,
                'investment_score': 8.6,
                'rental_yield': 3.0,
                'schools_nearby': 10,
                'hospitals_nearby': 4,
                'malls_nearby': 4,
                'metro_distance': '1.8 km',
                'growth_summary': 'Well-established residential area with good social infrastructure. Strong demand from both investors and end-users.'
            },
            {
                'city': 'Pune',
                'area': 'Koregaon Park',
                'price_trend_3yr': 12.8,
                'investment_score': 8.3,
                'rental_yield': 3.2,
                'schools_nearby': 9,
                'hospitals_nearby': 4,
                'malls_nearby': 3,
                'metro_distance': '2.2 km',
                'growth_summary': 'Premium residential area with good connectivity. Strong rental demand from IT professionals.'
            },
            {
                'city': 'Pune',
                'area': 'Hinjewadi',
                'price_trend_3yr': 15.1,
                'investment_score': 8.7,
                'rental_yield': 3.6,
                'schools_nearby': 7,
                'hospitals_nearby': 3,
                'malls_nearby': 2,
                'metro_distance': '3.5 km',
                'growth_summary': 'Major IT hub with high rental yield. Excellent appreciation potential due to commercial development.'
            }
        ]
        
        # Insert sample data
        for data in sample_data:
            insight = LocalityInsight(**data)
            db.session.add(insight)
        
        db.session.commit()
        print(f"✅ Successfully seeded {len(sample_data)} locality insights!")
        
        # Display seeded data
        insights = LocalityInsight.query.all()
        print("\n📊 Seeded Locality Insights:")
        for insight in insights:
            print(f"  📍 {insight.city} - {insight.area}")
            print(f"     💰 Investment Score: {insight.investment_score}/10")
            print(f"     📈 Price Trend: {insight.price_trend_3yr}%")
            print(f"     🏠 Rental Yield: {insight.rental_yield}%")
            print(f"     🏫 Schools: {insight.schools_nearby}")
            print(f"     🏥 Hospitals: {insight.hospitals_nearby}")
            print(f"     🛍️ Malls: {insight.malls_nearby}")
            print(f"     🚇 Metro: {insight.metro_distance}")
            print(f"     📝 {insight.growth_summary[:80]}...")
            print()

if __name__ == '__main__':
    seed_locality_data()
