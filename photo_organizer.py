#!/usr/bin/env python3
"""
Photo Organizer - Face Recognition Based Photo Classification
Similar to Google Photos face recognition feature

This script takes a reference photo of a target person and classifies
all images in a directory into two categories:
1. WithPerson - images containing the target person
2. WithoutPerson - images not containing the target person
"""

import os
import sys
import argparse
import shutil
from pathlib import Path
import face_recognition
import cv2
from PIL import Image
import numpy as np


class PhotoOrganizer:
    def __init__(self, reference_image_path, input_directory, output_directory):
        """
        Initialize the PhotoOrganizer
        
        Args:
            reference_image_path (str): Path to the reference photo of target person
            input_directory (str): Directory containing photos to classify
            output_directory (str): Directory where organized photos will be saved
        """
        self.reference_image_path = Path(reference_image_path)
        self.input_directory = Path(input_directory)
        self.output_directory = Path(output_directory)
        self.target_encoding = None
        self.with_person_dir = self.output_directory / "WithPerson"
        self.without_person_dir = self.output_directory / "WithoutPerson"
        
        # Create output directories
        self.with_person_dir.mkdir(parents=True, exist_ok=True)
        self.without_person_dir.mkdir(parents=True, exist_ok=True)
        
        # Supported image formats
        self.supported_formats = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif'}
    
    def load_reference_face(self):
        """
        Load and encode the reference face from the target person's photo
        
        Returns:
            bool: True if face encoding was successful, False otherwise
        """
        try:
            print(f"Loading reference image: {self.reference_image_path}")
            
            # Load the reference image
            reference_image = face_recognition.load_image_file(str(self.reference_image_path))
            
            # Find face encodings in the reference image
            face_encodings = face_recognition.face_encodings(reference_image)
            
            if len(face_encodings) == 0:
                print("ERROR: No face found in the reference image!")
                return False
            elif len(face_encodings) > 1:
                print(f"WARNING: Multiple faces found in reference image. Using the first one.")
            
            # Use the first face encoding as our target
            self.target_encoding = face_encodings[0]
            print("✓ Reference face loaded successfully")
            return True
            
        except Exception as e:
            print(f"ERROR loading reference image: {e}")
            return False
    
    def get_image_files(self):
        """
        Get all supported image files from the input directory
        
        Returns:
            list: List of Path objects for image files
        """
        image_files = []
        
        for file_path in self.input_directory.rglob('*'):
            if file_path.is_file() and file_path.suffix.lower() in self.supported_formats:
                image_files.append(file_path)
        
        return image_files
    
    def classify_image(self, image_path):
        """
        Classify a single image based on whether it contains the target person
        
        Args:
            image_path (Path): Path to the image to classify
            
        Returns:
            tuple: (classification, confidence, explanation)
                - classification: 'WithPerson' or 'WithoutPerson'
                - confidence: float between 0 and 1
                - explanation: string explaining the decision
        """
        try:
            # Load the image
            image = face_recognition.load_image_file(str(image_path))
            
            # Find face locations and encodings
            face_locations = face_recognition.face_locations(image)
            face_encodings = face_recognition.face_encodings(image, face_locations)
            
            if len(face_encodings) == 0:
                return 'WithoutPerson', 1.0, "No faces detected in image"
            
            # Compare each face with the target person
            matches = face_recognition.compare_faces([self.target_encoding], face_encodings[0])
            distances = face_recognition.face_distance([self.target_encoding], face_encodings[0])
            
            # If multiple faces, check all of them
            if len(face_encodings) > 1:
                for encoding in face_encodings[1:]:
                    match = face_recognition.compare_faces([self.target_encoding], encoding)
                    distance = face_recognition.face_distance([self.target_encoding], encoding)
                    if match[0] and distance[0] < distances[0]:
                        matches = match
                        distances = distance
            
            # Determine classification based on face distance
            face_distance = distances[0]
            
            if matches[0]:
                if face_distance < 0.4:  # High confidence match
                    confidence = 1.0 - face_distance
                    return 'WithPerson', confidence, f"Target person detected (distance: {face_distance:.3f})"
                elif face_distance < 0.6:  # Medium confidence match
                    confidence = 0.7 - (face_distance - 0.4) * 0.5
                    return 'WithPerson', confidence, f"Target person likely detected (distance: {face_distance:.3f})"
                else:  # Low confidence match
                    confidence = 0.3
                    return 'WithoutPerson', confidence, f"Uncertain match (distance: {face_distance:.3f})"
            else:
                return 'WithoutPerson', 1.0, "Target person not detected"
                
        except Exception as e:
            return 'WithoutPerson', 0.0, f"Error processing image: {e}"
    
    def copy_image(self, source_path, classification):
        """
        Copy image to the appropriate output directory
        
        Args:
            source_path (Path): Source image path
            classification (str): 'WithPerson' or 'WithoutPerson'
        """
        try:
            # Determine destination directory
            if classification == 'WithPerson':
                dest_dir = self.with_person_dir
            else:
                dest_dir = self.without_person_dir
            
            # Create destination path, handling duplicate names
            dest_path = dest_dir / source_path.name
            counter = 1
            while dest_path.exists():
                stem = source_path.stem
                suffix = source_path.suffix
                dest_path = dest_dir / f"{stem}_{counter}{suffix}"
                counter += 1
            
            # Copy the file
            shutil.copy2(source_path, dest_path)
            return dest_path
            
        except Exception as e:
            print(f"Error copying {source_path}: {e}")
            return None
    
    def organize_photos(self):
        """
        Main method to organize all photos in the input directory
        """
        print("Starting photo organization process...")
        
        # Load reference face
        if not self.load_reference_face():
            return False
        
        # Get all image files
        image_files = self.get_image_files()
        print(f"Found {len(image_files)} image files to process")
        
        if len(image_files) == 0:
            print("No image files found in the input directory")
            return False
        
        # Process each image
        with_person_count = 0
        without_person_count = 0
        error_count = 0
        
        for i, image_path in enumerate(image_files, 1):
            print(f"\nProcessing {i}/{len(image_files)}: {image_path.name}")
            
            # Classify the image
            classification, confidence, explanation = self.classify_image(image_path)
            
            print(f"  Classification: {classification}")
            print(f"  Confidence: {confidence:.2f}")
            print(f"  Explanation: {explanation}")
            
            # Copy to appropriate directory
            dest_path = self.copy_image(image_path, classification)
            
            if dest_path:
                print(f"  ✓ Copied to: {dest_path}")
                if classification == 'WithPerson':
                    with_person_count += 1
                else:
                    without_person_count += 1
            else:
                error_count += 1
        
        # Print summary
        print(f"\n{'='*50}")
        print("ORGANIZATION COMPLETE!")
        print(f"{'='*50}")
        print(f"Total images processed: {len(image_files)}")
        print(f"With target person: {with_person_count}")
        print(f"Without target person: {without_person_count}")
        print(f"Errors: {error_count}")
        print(f"\nResults saved to:")
        print(f"  WithPerson folder: {self.with_person_dir}")
        print(f"  WithoutPerson folder: {self.without_person_dir}")
        
        return True


def main():
    parser = argparse.ArgumentParser(
        description="Organize photos based on face recognition",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python photo_organizer.py reference.jpg /path/to/photos /path/to/output
  python photo_organizer.py --reference person.jpg --input ./photos --output ./organized
        """
    )
    
    parser.add_argument('reference', help='Path to reference photo of target person')
    parser.add_argument('input', help='Directory containing photos to organize')
    parser.add_argument('output', help='Directory where organized photos will be saved')
    parser.add_argument('--reference', dest='reference_alt', help='Alternative reference parameter')
    parser.add_argument('--input', dest='input_alt', help='Alternative input parameter')
    parser.add_argument('--output', dest='output_alt', help='Alternative output parameter')
    
    args = parser.parse_args()
    
    # Handle both positional and named arguments
    reference_path = args.reference_alt or args.reference
    input_dir = args.input_alt or args.input
    output_dir = args.output_alt or args.output
    
    # Validate paths
    if not os.path.exists(reference_path):
        print(f"ERROR: Reference image not found: {reference_path}")
        sys.exit(1)
    
    if not os.path.exists(input_dir):
        print(f"ERROR: Input directory not found: {input_dir}")
        sys.exit(1)
    
    # Create PhotoOrganizer and run
    organizer = PhotoOrganizer(reference_path, input_dir, output_dir)
    success = organizer.organize_photos()
    
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()
