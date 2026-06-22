#!/usr/bin/env python3
"""
Verify Gallery Images Fix
Check the current state of gallery images after cleanup
"""

import os
import sys

# Add parent directory to path to import app modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import db, Property
from app import create_app

def verify_gallery_images():
    """Verify gallery images after cleanup"""
    print("=== Verifying Gallery Images Fix ===")
    
    properties = Property.query.all()
    
    total_properties = len(properties)
    properties_with_gallery = 0
    total_gallery_images = 0
    max_gallery_count = 0
    min_gallery_count = float('inf')
    
    print(f"\nAnalyzing {total_properties} properties...")
    
    for p in properties:
        if p.gallery_images:
            gallery_count = len(p.gallery_images)
            properties_with_gallery += 1
            total_gallery_images += gallery_count
            max_gallery_count = max(max_gallery_count, gallery_count)
            min_gallery_count = min(min_gallery_count, gallery_count)
            
            # Show properties with high gallery counts
            if gallery_count > 5:
                print(f"  - {p.title}: {gallery_count} gallery images")
    
    print(f"\n=== Gallery Images Summary ===")
    print(f"Total Properties: {total_properties}")
    print(f"Properties with Gallery: {properties_with_gallery}")
    print(f"Total Gallery Images: {total_gallery_images}")
    print(f"Average Gallery Images: {total_gallery_images / properties_with_gallery:.1f}" if properties_with_gallery > 0 else "N/A")
    print(f"Max Gallery Images: {max_gallery_count}")
    print(f"Min Gallery Images: {min_gallery_count if min_gallery_count != float('inf') else 0}")
    
    # Check for any issues
    issues = []
    for p in properties:
        if p.gallery_images:
            if isinstance(p.gallery_images, str):
                issues.append(f"{p.title}: Still stored as string")
            elif len(p.gallery_images) > 10:
                issues.append(f"{p.title}: More than 10 images ({len(p.gallery_images)})")
    
    if issues:
        print(f"\n=== Issues Found ===")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print(f"\n[SUCCESS] All gallery images are properly formatted!")
        print(f"[SUCCESS] No property has more than 10 gallery images!")
        print(f"[SUCCESS] All gallery images are stored as lists, not strings!")

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        verify_gallery_images()
