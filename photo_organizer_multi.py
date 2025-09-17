#!/usr/bin/env python3
"""
Enhanced Photo Organizer - Multiple Reference Photos Support
This version supports multiple reference photos for improved accuracy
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


class MultiReferencePhotoOrganizer:
    def __init__(self, reference_images, input_directory, output_directory):
        """
        Initialize the PhotoOrganizer with multiple reference images
        
        Args:
            reference_images (list): List of paths to reference photos of target person
            input_directory (str): Directory containing photos to classify
            output_directory (str): Directory where organized photos will be saved
        """
        self.reference_images = [Path(img) for img in reference_images]
        self.input_directory = Path(input_directory)
        self.output_directory = Path(output_directory)
        self.target_encodings = []  # List of face encodings from all reference photos
        self.with_person_dir = self.output_directory / "WithPerson"
        self.without_person_dir = self.output_directory / "WithoutPerson"
        
        # Create output directories
        self.with_person_dir.mkdir(parents=True, exist_ok=True)
        self.without_person_dir.mkdir(parents=True, exist_ok=True)
        
        # Supported image formats
        self.supported_formats = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif'}
    
    def load_reference_faces(self):
        """
        Load and encode faces from all reference photos
        
        Returns:
            bool: True if at least one face encoding was successful, False otherwise
        """
        successful_encodings = 0
        
        for i, ref_path in enumerate(self.reference_images, 1):
            try:
                print(f"Loading reference image {i}/{len(self.reference_images)}: {ref_path.name}")
                
                # Load the reference image
                reference_image = face_recognition.load_image_file(str(ref_path))
                
                # Find face encodings in the reference image
                face_encodings = face_recognition.face_encodings(reference_image)
                
                if len(face_encodings) == 0:
                    print(f"  WARNING: No face found in {ref_path.name}")
                    continue
                elif len(face_encodings) > 1:
                    print(f"  WARNING: Multiple faces found in {ref_path.name}. Using the first one.")
                
                # Add the first face encoding to our collection
                self.target_encodings.append(face_encodings[0])
                successful_encodings += 1
                print(f"  ✓ Face encoding loaded successfully")
                
            except Exception as e:
                print(f"  ERROR loading {ref_path.name}: {e}")
                continue
        
        if successful_encodings == 0:
            print("ERROR: No valid face encodings found in any reference images!")
            return False
        
        print(f"\n✓ Successfully loaded {successful_encodings} face encodings from {len(self.reference_images)} reference images")
        return True
    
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
        Uses the best match across all reference encodings
        
        Args:
            image_path (Path): Path to the image to classify
            
        Returns:
            tuple: (classification, confidence, explanation)
        """
        try:
            # Load the image
            image = face_recognition.load_image_file(str(image_path))
            
            # Find face locations and encodings
            face_locations = face_recognition.face_locations(image)
            face_encodings = face_recognition.face_encodings(image, face_locations)
            
            if len(face_encodings) == 0:
                return 'WithoutPerson', 1.0, "No faces detected in image"
            
            # Compare each face in the image with all reference encodings
            best_match_distance = float('inf')
            best_match_found = False
            
            for face_encoding in face_encodings:
                # Calculate distances to all reference encodings
                distances = face_recognition.face_distance(self.target_encodings, face_encoding)
                
                # Find the best match (minimum distance)
                min_distance = min(distances)
                
                if min_distance < best_match_distance:
                    best_match_distance = min_distance
                    best_match_found = min_distance < 0.6  # Threshold for considering it a match
            
            # Determine classification based on best match distance
            if best_match_found:
                if best_match_distance < 0.4:  # High confidence match
                    confidence = 1.0 - best_match_distance
                    return 'WithPerson', confidence, f"Target person detected (best distance: {best_match_distance:.3f})"
                elif best_match_distance < 0.6:  # Medium confidence match
                    confidence = 0.7 - (best_match_distance - 0.4) * 0.5
                    return 'WithPerson', confidence, f"Target person likely detected (best distance: {best_match_distance:.3f})"
                else:  # Low confidence match
                    confidence = 0.3
                    return 'WithoutPerson', confidence, f"Uncertain match (best distance: {best_match_distance:.3f})"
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
        print("Starting photo organization process with multiple reference photos...")
        
        # Load reference faces
        if not self.load_reference_faces():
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
        print(f"Reference photos used: {len(self.target_encodings)}")
        print(f"\nResults saved to:")
        print(f"  WithPerson folder: {self.with_person_dir}")
        print(f"  WithoutPerson folder: {self.without_person_dir}")
        
        return True


def main():
    parser = argparse.ArgumentParser(
        description="Organize photos based on face recognition with multiple reference photos",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python photo_organizer_multi.py reference1.jpg reference2.jpg /path/to/photos /path/to/output
  python photo_organizer_multi.py --references ref1.jpg ref2.jpg ref3.jpg --input ./photos --output ./organized
        """
    )
    
    parser.add_argument('references', nargs='+', help='Reference photos of target person (one or more)')
    parser.add_argument('input', help='Directory containing photos to organize')
    parser.add_argument('output', help='Directory where organized photos will be saved')
    parser.add_argument('--references', dest='references_alt', nargs='+', help='Alternative references parameter')
    parser.add_argument('--input', dest='input_alt', help='Alternative input parameter')
    parser.add_argument('--output', dest='output_alt', help='Alternative output parameter')
    
    args = parser.parse_args()
    
    # Handle both positional and named arguments
    reference_paths = args.references_alt or args.references
    input_dir = args.input_alt or args.input
    output_dir = args.output_alt or args.output
    
    # Validate paths
    for ref_path in reference_paths:
        if not os.path.exists(ref_path):
            print(f"ERROR: Reference image not found: {ref_path}")
            sys.exit(1)
    
    if not os.path.exists(input_dir):
        print(f"ERROR: Input directory not found: {input_dir}")
        sys.exit(1)
    
    # Create PhotoOrganizer and run
    organizer = MultiReferencePhotoOrganizer(reference_paths, input_dir, output_dir)
    success = organizer.organize_photos()
    
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()
