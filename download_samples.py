#!/usr/bin/env python3
"""
Download Sample Images for Testing Photo Organizer
Downloads sample images from Unsplash for testing purposes
"""

import os
import requests
from pathlib import Path
import time


def download_image(url, filename, directory):
    """
    Download an image from URL and save it to the specified directory
    
    Args:
        url (str): URL of the image to download
        filename (str): Name to save the file as
        directory (Path): Directory to save the file in
    """
    try:
        # Create directory if it doesn't exist
        directory.mkdir(parents=True, exist_ok=True)
        
        # Download the image
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        # Save the image
        file_path = directory / filename
        with open(file_path, 'wb') as f:
            f.write(response.content)
        
        print(f"✓ Downloaded: {filename}")
        return True
        
    except Exception as e:
        print(f"✗ Failed to download {filename}: {e}")
        return False


def download_sample_images():
    """
    Download sample images for testing the photo organizer
    """
    print("Downloading sample images for testing...")
    print("=" * 50)
    
    # Create sample directories
    sample_dir = Path("sample_images")
    reference_dir = sample_dir / "reference"
    test_dir = sample_dir / "test_photos"
    
    # Sample images from Unsplash (free stock photos)
    # These are high-quality, diverse images perfect for testing
    
    # Reference photos (clear, single person)
    reference_images = [
        {
            "url": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=400&fit=crop&crop=face",
            "filename": "reference_person_1.jpg",
            "description": "Clear front-facing portrait"
        },
        {
            "url": "https://images.unsplash.com/photo-1494790108755-2616b612b786?w=400&h=400&fit=crop&crop=face",
            "filename": "reference_person_2.jpg",
            "description": "Professional headshot"
        }
    ]
    
    # Test photos (mix of with/without person)
    test_images = [
        # Photos WITH the person (using same model as reference)
        {
            "url": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=600&h=400&fit=crop",
            "filename": "with_person_1.jpg",
            "description": "Same person, different angle"
        },
        {
            "url": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=600&h=400&fit=crop&crop=face",
            "filename": "with_person_2.jpg",
            "description": "Same person, close-up"
        },
        {
            "url": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=600&h=400&fit=crop",
            "filename": "with_person_3.jpg",
            "description": "Same person, casual setting"
        },
        
        # Photos WITHOUT the person
        {
            "url": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=600&h=400&fit=crop",
            "filename": "without_person_1.jpg",
            "description": "Landscape photo"
        },
        {
            "url": "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=600&h=400&fit=crop",
            "filename": "without_person_2.jpg",
            "description": "Forest scene"
        },
        {
            "url": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=600&h=400&fit=crop",
            "filename": "without_person_3.jpg",
            "description": "Mountain landscape"
        },
        {
            "url": "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=600&h=400&fit=crop",
            "filename": "without_person_4.jpg",
            "description": "Nature scene"
        },
        
        # Different person (should be classified as without_person)
        {
            "url": "https://images.unsplash.com/photo-1494790108755-2616b612b786?w=600&h=400&fit=crop",
            "filename": "different_person_1.jpg",
            "description": "Different person"
        },
        {
            "url": "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=600&h=400&fit=crop",
            "filename": "different_person_2.jpg",
            "description": "Another different person"
        }
    ]
    
    # Download reference images
    print("Downloading reference images...")
    reference_success = 0
    for img in reference_images:
        if download_image(img["url"], img["filename"], reference_dir):
            reference_success += 1
        time.sleep(1)  # Be respectful to the API
    
    # Download test images
    print(f"\nDownloading test images...")
    test_success = 0
    for img in test_images:
        if download_image(img["url"], img["filename"], test_dir):
            test_success += 1
        time.sleep(1)  # Be respectful to the API
    
    # Summary
    print(f"\n{'='*50}")
    print("DOWNLOAD SUMMARY")
    print(f"{'='*50}")
    print(f"Reference images: {reference_success}/{len(reference_images)}")
    print(f"Test images: {test_success}/{len(test_images)}")
    print(f"Total: {reference_success + test_success}/{len(reference_images) + len(test_images)}")
    
    if reference_success > 0 and test_success > 0:
        print(f"\n✓ Sample images ready for testing!")
        print(f"\nTo test the photo organizer:")
        print(f"  python photo_organizer.py sample_images/reference/reference_person_1.jpg sample_images/test_photos sample_images/organized")
        
        print(f"\nExpected results:")
        print(f"  WithPerson folder: 3 images (with_person_1.jpg, with_person_2.jpg, with_person_3.jpg)")
        print(f"  WithoutPerson folder: 6 images (landscapes + different people)")
    else:
        print(f"\n✗ Some downloads failed. Please check your internet connection and try again.")


def create_test_structure():
    """
    Create a simple test structure with placeholder images
    """
    print("Creating test structure with placeholder images...")
    
    # Create directories
    test_dir = Path("test_structure")
    reference_dir = test_dir / "reference"
    photos_dir = test_dir / "photos"
    organized_dir = test_dir / "organized"
    
    for dir_path in [reference_dir, photos_dir, organized_dir]:
        dir_path.mkdir(parents=True, exist_ok=True)
    
    # Create placeholder files
    placeholder_files = [
        (reference_dir / "reference_person.jpg", "Reference photo of target person"),
        (photos_dir / "family_photo.jpg", "Family photo with target person"),
        (photos_dir / "landscape.jpg", "Landscape without people"),
        (photos_dir / "group_photo.jpg", "Group photo with target person"),
        (photos_dir / "vacation.jpg", "Vacation photo without target person"),
    ]
    
    for file_path, description in placeholder_files:
        with open(file_path, 'w') as f:
            f.write(f"# {description}\n# Replace this file with an actual image\n")
        print(f"Created placeholder: {file_path}")
    
    print(f"\n✓ Test structure created!")
    print(f"Replace the placeholder files with actual images and run:")
    print(f"  python photo_organizer.py test_structure/reference/reference_person.jpg test_structure/photos test_structure/organized")


def main():
    print("SnapSort Sample Image Downloader")
    print("=" * 50)
    
    choice = input("Choose an option:\n1. Download sample images from internet\n2. Create test structure with placeholders\n3. Both\nEnter choice (1/2/3): ").strip()
    
    if choice in ['1', '3']:
        try:
            download_sample_images()
        except ImportError:
            print("Error: requests library not found. Install it with: pip install requests")
            return
    
    if choice in ['2', '3']:
        create_test_structure()
    
    if choice not in ['1', '2', '3']:
        print("Invalid choice. Creating test structure...")
        create_test_structure()


if __name__ == "__main__":
    main()
