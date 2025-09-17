#!/usr/bin/env python3
"""
Create Test Images for Photo Organizer
Generates simple test images using Python's built-in libraries
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import random


def create_simple_face_image(width=400, height=400, face_color=(255, 220, 177), hair_color=(101, 67, 33)):
    """
    Create a simple face image for testing
    
    Args:
        width (int): Image width
        height (int): Image height
        face_color (tuple): RGB color for face
        hair_color (tuple): RGB color for hair
    
    Returns:
        PIL.Image: Generated face image
    """
    # Create image with white background
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    # Draw face (oval)
    face_width = width // 2
    face_height = height // 2
    face_x = (width - face_width) // 2
    face_y = (height - face_height) // 2
    
    draw.ellipse([face_x, face_y, face_x + face_width, face_y + face_height], 
                 fill=face_color, outline='black', width=2)
    
    # Draw hair
    hair_y = face_y - 20
    draw.ellipse([face_x - 10, hair_y, face_x + face_width + 10, face_y + 40], 
                 fill=hair_color, outline='black', width=2)
    
    # Draw eyes
    eye_size = 15
    left_eye_x = face_x + face_width // 3
    right_eye_x = face_x + 2 * face_width // 3
    eye_y = face_y + face_height // 3
    
    draw.ellipse([left_eye_x - eye_size, eye_y - eye_size, 
                  left_eye_x + eye_size, eye_y + eye_size], 
                 fill='white', outline='black', width=2)
    draw.ellipse([right_eye_x - eye_size, eye_y - eye_size, 
                  right_eye_x + eye_size, eye_y + eye_size], 
                 fill='white', outline='black', width=2)
    
    # Draw pupils
    pupil_size = 8
    draw.ellipse([left_eye_x - pupil_size, eye_y - pupil_size, 
                  left_eye_x + pupil_size, eye_y + pupil_size], 
                 fill='black')
    draw.ellipse([right_eye_x - pupil_size, eye_y - pupil_size, 
                  right_eye_x + pupil_size, eye_y + pupil_size], 
                 fill='black')
    
    # Draw nose
    nose_x = face_x + face_width // 2
    nose_y = face_y + face_height // 2
    draw.ellipse([nose_x - 5, nose_y - 5, nose_x + 5, nose_y + 5], 
                 fill=face_color, outline='black', width=1)
    
    # Draw mouth
    mouth_x = face_x + face_width // 2
    mouth_y = face_y + 2 * face_height // 3
    draw.arc([mouth_x - 20, mouth_y - 10, mouth_x + 20, mouth_y + 10], 
             0, 180, fill='black', width=3)
    
    return img


def create_landscape_image(width=600, height=400):
    """
    Create a simple landscape image for testing
    
    Args:
        width (int): Image width
        height (int): Image height
    
    Returns:
        PIL.Image: Generated landscape image
    """
    # Create image with sky background
    img = Image.new('RGB', (width, height), (135, 206, 235))  # Sky blue
    draw = ImageDraw.Draw(img)
    
    # Draw mountains
    mountain_points = [
        (0, height),
        (width // 4, height // 3),
        (width // 2, height // 2),
        (3 * width // 4, height // 4),
        (width, height // 3),
        (width, height)
    ]
    draw.polygon(mountain_points, fill=(139, 69, 19))  # Brown mountains
    
    # Draw sun
    sun_x = 3 * width // 4
    sun_y = height // 4
    sun_radius = 30
    draw.ellipse([sun_x - sun_radius, sun_y - sun_radius, 
                  sun_x + sun_radius, sun_y + sun_radius], 
                 fill=(255, 255, 0))  # Yellow sun
    
    # Draw some trees
    for i in range(5):
        tree_x = random.randint(50, width - 50)
        tree_y = height - 100
        tree_height = random.randint(50, 100)
        
        # Tree trunk
        draw.rectangle([tree_x - 5, tree_y, tree_x + 5, tree_y + tree_height], 
                       fill=(101, 67, 33))
        
        # Tree leaves
        draw.ellipse([tree_x - 20, tree_y - 20, tree_x + 20, tree_y + 20], 
                     fill=(34, 139, 34))
    
    return img


def create_test_images():
    """
    Create a set of test images for the photo organizer
    """
    print("Creating test images...")
    print("=" * 50)
    
    # Create directories
    test_dir = Path("test_images")
    reference_dir = test_dir / "reference"
    photos_dir = test_dir / "photos"
    
    for dir_path in [reference_dir, photos_dir]:
        dir_path.mkdir(parents=True, exist_ok=True)
    
    # Create reference images (clear faces)
    print("Creating reference images...")
    
    # Reference person 1
    ref_img1 = create_simple_face_image(400, 400, (255, 220, 177), (101, 67, 33))
    ref_img1.save(reference_dir / "reference_person_1.jpg")
    print("✓ Created: reference_person_1.jpg")
    
    # Reference person 2 (slightly different)
    ref_img2 = create_simple_face_image(400, 400, (255, 200, 150), (139, 69, 19))
    ref_img2.save(reference_dir / "reference_person_2.jpg")
    print("✓ Created: reference_person_2.jpg")
    
    # Create test photos
    print("\nCreating test photos...")
    
    # Photos with the same person (should be classified as WithPerson)
    for i in range(3):
        # Create variations of the same face
        face_img = create_simple_face_image(600, 400, (255, 220, 177), (101, 67, 33))
        
        # Add some variation (different background colors)
        bg_colors = [(240, 240, 240), (220, 220, 255), (255, 240, 220)]
        bg_img = Image.new('RGB', (600, 400), bg_colors[i])
        bg_img.paste(face_img, (100, 0))
        
        bg_img.save(photos_dir / f"with_person_{i+1}.jpg")
        print(f"✓ Created: with_person_{i+1}.jpg")
    
    # Photos without the person (should be classified as WithoutPerson)
    for i in range(4):
        landscape_img = create_landscape_image(600, 400)
        landscape_img.save(photos_dir / f"without_person_{i+1}.jpg")
        print(f"✓ Created: without_person_{i+1}.jpg")
    
    # Different person (should be classified as WithoutPerson)
    different_person = create_simple_face_image(600, 400, (255, 200, 150), (139, 69, 19))
    different_person.save(photos_dir / "different_person.jpg")
    print("✓ Created: different_person.jpg")
    
    print(f"\n{'='*50}")
    print("TEST IMAGES CREATED!")
    print(f"{'='*50}")
    print(f"Reference images: 2")
    print(f"Test photos: 8")
    print(f"Total: 10 images")
    
    print(f"\nTo test the photo organizer:")
    print(f"  python photo_organizer.py test_images/reference/reference_person_1.jpg test_images/photos test_images/organized")
    
    print(f"\nExpected results:")
    print(f"  WithPerson folder: 3 images (with_person_1.jpg, with_person_2.jpg, with_person_3.jpg)")
    print(f"  WithoutPerson folder: 5 images (landscapes + different person)")


def main():
    print("SnapSort Test Image Creator")
    print("=" * 50)
    
    choice = input("Create test images? (y/n): ").strip().lower()
    
    if choice in ['y', 'yes']:
        create_test_images()
    else:
        print("Test image creation cancelled.")


if __name__ == "__main__":
    main()
