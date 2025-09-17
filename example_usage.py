#!/usr/bin/env python3
"""
Example usage script for SnapSort Photo Organizer
This script demonstrates how to use the PhotoOrganizer class programmatically
"""

import os
from pathlib import Path
from photo_organizer import PhotoOrganizer


def example_usage():
    """
    Example of how to use the PhotoOrganizer class
    """
    
    # Example paths (modify these to match your setup)
    reference_photo = "reference_person.jpg"  # Path to reference photo
    input_directory = "./sample_photos"       # Directory with photos to organize
    output_directory = "./organized_photos"   # Where to save organized photos
    
    # Check if paths exist
    if not os.path.exists(reference_photo):
        print(f"Reference photo not found: {reference_photo}")
        print("Please provide a valid reference photo path")
        return
    
    if not os.path.exists(input_directory):
        print(f"Input directory not found: {input_directory}")
        print("Please provide a valid input directory path")
        return
    
    # Create PhotoOrganizer instance
    organizer = PhotoOrganizer(
        reference_image_path=reference_photo,
        input_directory=input_directory,
        output_directory=output_directory
    )
    
    # Run the organization process
    print("Starting photo organization...")
    success = organizer.organize_photos()
    
    if success:
        print("\nPhoto organization completed successfully!")
    else:
        print("\nPhoto organization failed. Please check the error messages above.")


def create_sample_structure():
    """
    Create a sample directory structure for testing
    """
    sample_dirs = [
        "sample_photos",
        "organized_photos",
        "organized_photos/WithPerson",
        "organized_photos/WithoutPerson"
    ]
    
    for dir_path in sample_dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        print(f"Created directory: {dir_path}")
    
    print("\nSample directory structure created!")
    print("Please add:")
    print("1. A reference photo named 'reference_person.jpg'")
    print("2. Some photos to organize in the 'sample_photos' directory")
    print("3. Run: python example_usage.py")


if __name__ == "__main__":
    print("SnapSort Photo Organizer - Example Usage")
    print("=" * 50)
    
    # Check if we should create sample structure
    if not os.path.exists("sample_photos"):
        print("Sample directories not found. Creating sample structure...")
        create_sample_structure()
    else:
        print("Running photo organization example...")
        example_usage()
