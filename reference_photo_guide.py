#!/usr/bin/env python3
"""
Reference Photo Guide - Helps determine if you need multiple reference photos
"""

import os
from pathlib import Path


def analyze_photo_collection(photo_directory):
    """
    Analyze a photo collection to determine if multiple reference photos would be beneficial
    
    Args:
        photo_directory (str): Path to directory containing photos to analyze
    """
    photo_dir = Path(photo_directory)
    
    if not photo_dir.exists():
        print(f"Directory not found: {photo_directory}")
        return
    
    # Get all image files
    supported_formats = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif'}
    image_files = []
    
    for file_path in photo_dir.rglob('*'):
        if file_path.is_file() and file_path.suffix.lower() in supported_formats:
            image_files.append(file_path)
    
    print(f"Found {len(image_files)} images in {photo_directory}")
    
    if len(image_files) == 0:
        print("No images found to analyze")
        return
    
    # Analyze file names and dates for patterns
    print("\n" + "="*50)
    print("ANALYSIS RESULTS")
    print("="*50)
    
    # Check for date patterns (common in photo collections)
    date_patterns = 0
    for img in image_files[:10]:  # Check first 10 files
        name = img.name.lower()
        if any(pattern in name for pattern in ['2020', '2021', '2022', '2023', '2024']):
            date_patterns += 1
    
    if date_patterns > 0:
        print("✓ Date patterns detected - Multiple reference photos RECOMMENDED")
        print("  Reason: Photos span multiple years, person's appearance may have changed")
    else:
        print("? No clear date patterns - Single reference photo may be sufficient")
    
    # Check for different file sizes (indicates different cameras/quality)
    file_sizes = [img.stat().st_size for img in image_files[:20]]
    size_variation = max(file_sizes) / min(file_sizes) if file_sizes else 1
    
    if size_variation > 10:
        print("✓ High file size variation - Multiple reference photos RECOMMENDED")
        print("  Reason: Photos from different cameras/devices, varying quality")
    else:
        print("? Low file size variation - Single reference photo may be sufficient")
    
    # Check for different directories (indicates different events/contexts)
    unique_dirs = len(set(img.parent for img in image_files))
    if unique_dirs > 5:
        print("✓ Multiple subdirectories - Multiple reference photos RECOMMENDED")
        print("  Reason: Photos from different events/contexts, varying conditions")
    else:
        print("? Few subdirectories - Single reference photo may be sufficient")


def recommend_reference_photos():
    """
    Provide recommendations for reference photo selection
    """
    print("\n" + "="*50)
    print("REFERENCE PHOTO RECOMMENDATIONS")
    print("="*50)
    
    print("\n📸 SINGLE REFERENCE PHOTO (Sufficient when):")
    print("  • Photos taken within 1-2 years")
    print("  • Similar lighting conditions")
    print("  • Person's appearance hasn't changed significantly")
    print("  • Photos from same camera/device")
    print("  • Similar photo contexts (indoor/outdoor)")
    
    print("\n📸📸 MULTIPLE REFERENCE PHOTOS (Recommended when):")
    print("  • Photos span multiple years (3+ years)")
    print("  • Different lighting conditions (indoor/outdoor)")
    print("  • Person has changed appearance (hair, glasses, weight)")
    print("  • Photos from different cameras/devices")
    print("  • Mix of formal and casual photos")
    print("  • Different angles (front-facing, side profiles)")
    
    print("\n🎯 IDEAL REFERENCE PHOTOS:")
    print("  1. Recent, clear front-facing photo")
    print("  2. Older photo (if collection spans years)")
    print("  3. Different lighting condition (indoor/outdoor)")
    print("  4. Different angle (if person has distinctive side profile)")
    print("  5. Different expression (smiling vs serious)")
    
    print("\n⚠️  AVOID:")
    print("  • Blurry or low-quality photos")
    print("  • Photos with multiple people")
    print("  • Extreme angles or partial faces")
    print("  • Photos with heavy filters or effects")


def main():
    print("SnapSort Reference Photo Guide")
    print("="*50)
    
    # Get user input
    photo_dir = input("Enter path to your photo collection (or press Enter to skip): ").strip()
    
    if photo_dir and os.path.exists(photo_dir):
        analyze_photo_collection(photo_dir)
    
    recommend_reference_photos()
    
    print("\n" + "="*50)
    print("NEXT STEPS")
    print("="*50)
    print("\nFor SINGLE reference photo:")
    print("  python photo_organizer.py reference.jpg ./photos ./organized")
    
    print("\nFor MULTIPLE reference photos:")
    print("  python photo_organizer_multi.py ref1.jpg ref2.jpg ref3.jpg ./photos ./organized")


if __name__ == "__main__":
    main()
