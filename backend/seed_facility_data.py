#!/usr/bin/env python3
"""
Seed script for Facility data
Run this script to populate the database with sample facility data
"""

from app import create_app
from models import db, Facility

def seed_facility_data():
    """Seed sample facility data"""
    app = create_app()
    
    with app.app_context():
        # Clear existing data
        Facility.query.delete()
        
        # Sample data for major Indian cities
        sample_data = [
            # Nagpur - Sadar
            {'city': 'Nagpur', 'area': 'Sadar', 'name': 'Delhi Public School', 'category': 'school', 'distance_km': 1.1},
            {'city': 'Nagpur', 'area': 'Sadar', 'name': 'St Mary School', 'category': 'school', 'distance_km': 1.4},
            {'city': 'Nagpur', 'area': 'Sadar', 'name': 'Apollo Clinic', 'category': 'hospital', 'distance_km': 1.2},
            {'city': 'Nagpur', 'area': 'Sadar', 'name': 'City Care Hospital', 'category': 'hospital', 'distance_km': 1.8},
            {'city': 'Nagpur', 'area': 'Sadar', 'name': 'Central Park', 'category': 'park', 'distance_km': 0.7},
            {'city': 'Nagpur', 'area': 'Sadar', 'name': 'City Mall', 'category': 'mall', 'distance_km': 1.3},
            {'city': 'Nagpur', 'area': 'Sadar', 'name': 'Sadar Metro Station', 'category': 'metro', 'distance_km': 0.5},
            {'city': 'Nagpur', 'area': 'Sadar', 'name': 'Spice Garden Restaurant', 'category': 'restaurant', 'distance_km': 0.8},
            
            # Nagpur - Civil Lines
            {'city': 'Nagpur', 'area': 'Civil Lines', 'name': 'Mount Carmel School', 'category': 'school', 'distance_km': 0.9},
            {'city': 'Nagpur', 'area': 'Civil Lines', 'name': 'St Francis School', 'category': 'school', 'distance_km': 1.2},
            {'city': 'Nagpur', 'area': 'Civil Lines', 'name': 'Wockhardt Hospital', 'category': 'hospital', 'distance_km': 1.5},
            {'city': 'Nagpur', 'area': 'Civil Lines', 'name': 'Lila Hospital', 'category': 'hospital', 'distance_km': 2.1},
            {'city': 'Nagpur', 'area': 'Civil Lines', 'name': 'Civil Lines Park', 'category': 'park', 'distance_km': 0.3},
            {'city': 'Nagpur', 'area': 'Civil Lines', 'name': 'Empress Mall', 'category': 'mall', 'distance_km': 1.7},
            {'city': 'Nagpur', 'area': 'Civil Lines', 'name': 'Civil Lines Metro', 'category': 'metro', 'distance_km': 0.6},
            {'city': 'Nagpur', 'area': 'Civil Lines', 'name': 'The Yellow Chili', 'category': 'restaurant', 'distance_km': 0.4},
            
            # Mumbai - Bandra
            {'city': 'Mumbai', 'area': 'Bandra', 'name': 'St Stanislaus School', 'category': 'school', 'distance_km': 0.8},
            {'city': 'Mumbai', 'area': 'Bandra', 'name': 'Arya Vidya Mandir', 'category': 'school', 'distance_km': 1.1},
            {'city': 'Mumbai', 'area': 'Bandra', 'name': 'Lilavati Hospital', 'category': 'hospital', 'distance_km': 1.3},
            {'city': 'Mumbai', 'area': 'Bandra', 'name': 'Bandra Holy Family Hospital', 'category': 'hospital', 'distance_km': 1.9},
            {'city': 'Mumbai', 'area': 'Bandra', 'name': 'Bandra Bandstand', 'category': 'park', 'distance_km': 0.5},
            {'city': 'Mumbai', 'area': 'Bandra', 'name': 'Linking Road', 'category': 'mall', 'distance_km': 0.7},
            {'city': 'Mumbai', 'area': 'Bandra', 'name': 'Bandra Metro Station', 'category': 'metro', 'distance_km': 0.3},
            {'city': 'Mumbai', 'area': 'Bandra', 'name': 'Salt Water Cafe', 'category': 'restaurant', 'distance_km': 0.6},
            
            # Mumbai - Andheri
            {'city': 'Mumbai', 'area': 'Andheri', 'name': 'Jamnabai Narsee School', 'category': 'school', 'distance_km': 1.2},
            {'city': 'Mumbai', 'area': 'Andheri', 'name': 'Billabong High School', 'category': 'school', 'distance_km': 1.5},
            {'city': 'Mumbai', 'area': 'Andheri', 'name': 'Kokilaben Hospital', 'category': 'hospital', 'distance_km': 0.9},
            {'city': 'Mumbai', 'area': 'Andheri', 'name': 'Cooper Hospital', 'category': 'hospital', 'distance_km': 1.7},
            {'city': 'Mumbai', 'area': 'Andheri', 'name': 'Juhu Beach', 'category': 'park', 'distance_km': 2.2},
            {'city': 'Mumbai', 'area': 'Andheri', 'name': 'Infinity Mall', 'category': 'mall', 'distance_km': 0.8},
            {'city': 'Mumbai', 'area': 'Andheri', 'name': 'Andheri Metro Station', 'category': 'metro', 'distance_km': 0.4},
            {'city': 'Mumbai', 'area': 'Andheri', 'name': 'Global Kitchen', 'category': 'restaurant', 'distance_km': 0.7},
            
            # Delhi - South Delhi
            {'city': 'Delhi', 'area': 'South Delhi', 'name': 'Delhi Public School', 'category': 'school', 'distance_km': 1.0},
            {'city': 'Delhi', 'area': 'South Delhi', 'name': 'Modern School', 'category': 'school', 'distance_km': 1.3},
            {'city': 'Delhi', 'area': 'South Delhi', 'name': 'AIIMS Hospital', 'category': 'hospital', 'distance_km': 2.1},
            {'city': 'Delhi', 'area': 'South Delhi', 'name': 'Safdarjung Hospital', 'category': 'hospital', 'distance_km': 1.8},
            {'city': 'Delhi', 'area': 'South Delhi', 'name': 'Lodhi Garden', 'category': 'park', 'distance_km': 0.6},
            {'city': 'Delhi', 'area': 'South Delhi', 'name': 'Select Citywalk Mall', 'category': 'mall', 'distance_km': 1.2},
            {'city': 'Delhi', 'area': 'South Delhi', 'name': 'Green Park Metro', 'category': 'metro', 'distance_km': 0.8},
            {'city': 'Delhi', 'area': 'South Delhi', 'name': 'Indian Accent', 'category': 'restaurant', 'distance_km': 1.5},
            
            # Delhi - Gurgaon
            {'city': 'Delhi', 'area': 'Gurgaon', 'name': 'Pathways School', 'category': 'school', 'distance_km': 1.4},
            {'city': 'Delhi', 'area': 'Gurgaon', 'name': 'Shri Ram School', 'category': 'school', 'distance_km': 1.7},
            {'city': 'Delhi', 'area': 'Gurgaon', 'name': 'Medanta Hospital', 'category': 'hospital', 'distance_km': 1.1},
            {'city': 'Delhi', 'area': 'Gurgaon', 'name': 'Artemis Hospital', 'category': 'hospital', 'distance_km': 1.9},
            {'city': 'Delhi', 'area': 'Gurgaon', 'name': 'Leisure Valley Park', 'category': 'park', 'distance_km': 0.8},
            {'city': 'Delhi', 'area': 'Gurgaon', 'name': 'Ambience Mall', 'category': 'mall', 'distance_km': 1.3},
            {'city': 'Delhi', 'area': 'Gurgaon', 'name': 'MG Road Metro', 'category': 'metro', 'distance_km': 0.5},
            {'city': 'Delhi', 'area': 'Gurgaon', 'name': 'Cyber Hub', 'category': 'restaurant', 'distance_km': 0.9},
            
            # Bangalore - Whitefield
            {'city': 'Bangalore', 'area': 'Whitefield', 'name': 'Whitefield Global School', 'category': 'school', 'distance_km': 1.2},
            {'city': 'Bangalore', 'area': 'Whitefield', 'name': 'Deens Academy', 'category': 'school', 'distance_km': 1.5},
            {'city': 'Bangalore', 'area': 'Whitefield', 'name': 'Columbia Asia Hospital', 'category': 'hospital', 'distance_km': 1.0},
            {'city': 'Bangalore', 'area': 'Whitefield', 'name': 'Sakra Hospital', 'category': 'hospital', 'distance_km': 1.8},
            {'city': 'Bangalore', 'area': 'Whitefield', 'name': 'Whitefield Park', 'category': 'park', 'distance_km': 0.7},
            {'city': 'Bangalore', 'area': 'Whitefield', 'name': 'Phoenix Mall', 'category': 'mall', 'distance_km': 1.1},
            {'city': 'Bangalore', 'area': 'Whitefield', 'name': 'Whitefield Metro', 'category': 'metro', 'distance_km': 0.4},
            {'city': 'Bangalore', 'area': 'Whitefield', 'name': 'Toit', 'category': 'restaurant', 'distance_km': 0.8},
            
            # Bangalore - Indiranagar
            {'city': 'Bangalore', 'area': 'Indiranagar', 'name': 'New Horizon School', 'category': 'school', 'distance_km': 0.9},
            {'city': 'Bangalore', 'area': 'Indiranagar', 'name': 'National Public School', 'category': 'school', 'distance_km': 1.2},
            {'city': 'Bangalore', 'area': 'Indiranagar', 'name': 'Manipal Hospital', 'category': 'hospital', 'distance_km': 1.4},
            {'city': 'Bangalore', 'area': 'Indiranagar', 'name': 'Columbia Hospital', 'category': 'hospital', 'distance_km': 2.0},
            {'city': 'Bangalore', 'area': 'Indiranagar', 'name': 'Indiranagar Park', 'category': 'park', 'distance_km': 0.3},
            {'city': 'Bangalore', 'area': 'Indiranagar', 'name': '100 Feet Road', 'category': 'mall', 'distance_km': 0.6},
            {'city': 'Bangalore', 'area': 'Indiranagar', 'name': 'Indiranagar Metro', 'category': 'metro', 'distance_km': 0.5},
            {'city': 'Bangalore', 'area': 'Indiranagar', 'name': 'Chai Point', 'category': 'restaurant', 'distance_km': 0.4},
            
            # Pune - Koregaon Park
            {'city': 'Pune', 'area': 'Koregaon Park', 'name': 'St Mary School', 'category': 'school', 'distance_km': 1.1},
            {'city': 'Pune', 'area': 'Koregaon Park', 'name': 'Bishop School', 'category': 'school', 'distance_km': 1.4},
            {'city': 'Pune', 'area': 'Koregaon Park', 'name': 'Jehangir Hospital', 'category': 'hospital', 'distance_km': 1.3},
            {'city': 'Pune', 'area': 'Koregaon Park', 'name': 'Ruby Hall Clinic', 'category': 'hospital', 'distance_km': 1.9},
            {'city': 'Pune', 'area': 'Koregaon Park', 'name': 'Koregaon Park Garden', 'category': 'park', 'distance_km': 0.2},
            {'city': 'Pune', 'area': 'Koregaon Park', 'name': 'Season Mall', 'category': 'mall', 'distance_km': 1.6},
            {'city': 'Pune', 'area': 'Koregaon Park', 'name': 'Koregaon Park Metro', 'category': 'metro', 'distance_km': 0.7},
            {'city': 'Pune', 'area': 'Koregaon Park', 'name': 'German Bakery', 'category': 'restaurant', 'distance_km': 0.5},
            
            # Pune - Hinjewadi
            {'city': 'Pune', 'area': 'Hinjewadi', 'name': 'Bliss School', 'category': 'school', 'distance_km': 1.5},
            {'city': 'Pune', 'area': 'Hinjewadi', 'name': 'SNBP School', 'category': 'school', 'distance_km': 1.8},
            {'city': 'Pune', 'area': 'Hinjewadi', 'name': 'Lifeline Hospital', 'category': 'hospital', 'distance_km': 2.2},
            {'city': 'Pune', 'area': 'Hinjewadi', 'name': 'Jupiter Hospital', 'category': 'hospital', 'distance_km': 2.8},
            {'city': 'Pune', 'area': 'Hinjewadi', 'name': 'Hinjewadi Park', 'category': 'park', 'distance_km': 0.9},
            {'city': 'Pune', 'area': 'Hinjewadi', 'name': 'Xion Mall', 'category': 'mall', 'distance_km': 1.3},
            {'city': 'Pune', 'area': 'Hinjewadi', 'name': 'Hinjewadi Metro', 'category': 'metro', 'distance_km': 0.6},
            {'city': 'Pune', 'area': 'Hinjewadi', 'name': 'Food Court', 'category': 'restaurant', 'distance_km': 0.4}
        ]
        
        # Insert sample data
        for data in sample_data:
            facility = Facility(**data)
            db.session.add(facility)
        
        db.session.commit()
        print(f"Successfully seeded {len(sample_data)} facilities!")
        
        # Display seeded data
        facilities = Facility.query.all()
        print("\nSeeded Facilities by City:")
        current_city = None
        for facility in facilities:
            if facility.city != current_city:
                current_city = facility.city
                print(f"\n{facility.city}:")
            print(f"  {facility.name} ({facility.category}) - {facility.distance_km} km")
        print()

if __name__ == '__main__':
    seed_facility_data()
