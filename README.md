# SnapSort - Photo Organizer

A face recognition-based photo organization system similar to Google Photos. Given a reference photo of a target person, this tool automatically classifies all images in a directory into two categories:

- **WithPerson**: Images containing the target person
- **WithoutPerson**: Images not containing the target person

## Features

- **Face Recognition**: Uses advanced face recognition technology to identify people in photos
- **Batch Processing**: Processes entire photo libraries automatically
- **Confidence Scoring**: Provides confidence levels for classification decisions
- **Borderline Case Handling**: Handles partial faces, masks, sunglasses, and other challenging scenarios
- **Duplicate Handling**: Automatically handles duplicate filenames in output directories
- **Multiple Format Support**: Supports JPG, PNG, BMP, TIFF, and other common image formats

## Installation

1. **Clone or download this repository**
2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

```bash
python photo_organizer.py <reference_photo> <input_directory> <output_directory>
```

### Examples

```bash
# Organize photos using a reference image
python photo_organizer.py person.jpg ./photos ./organized

# Using named parameters
python photo_organizer.py --reference person.jpg --input ./photos --output ./organized
```

### Parameters

- `reference_photo`: Path to a clear photo of the target person (should contain only one face for best results)
- `input_directory`: Directory containing all photos to be organized
- `output_directory`: Directory where organized photos will be saved

### Output Structure

The tool creates the following folder structure in your output directory:

```
output_directory/
├── WithPerson/          # Photos containing the target person
│   ├── photo1.jpg
│   ├── photo2.jpg
│   └── ...
└── WithoutPerson/       # Photos not containing the target person
    ├── photo3.jpg
    ├── photo4.jpg
    └── ...
```

## How It Works

1. **Reference Face Loading**: The system loads your reference photo and extracts face encodings
2. **Image Processing**: Each photo in the input directory is analyzed for faces
3. **Face Comparison**: Detected faces are compared against the reference face using advanced algorithms
4. **Classification**: Images are classified based on face similarity scores
5. **Organization**: Photos are copied to appropriate folders based on classification

## Classification Logic

The system uses face distance metrics to determine matches:

- **High Confidence Match** (distance < 0.4): Clear match, classified as WithPerson
- **Medium Confidence Match** (distance 0.4-0.6): Likely match, classified as WithPerson
- **Low Confidence Match** (distance > 0.6): Uncertain, classified as WithoutPerson
- **No Face Detected**: Automatically classified as WithoutPerson

## Tips for Best Results

### Reference Photo
- Use a clear, well-lit photo of the target person
- Face should be clearly visible and facing forward
- Avoid photos with multiple people (system will use the first face detected)
- Higher resolution photos generally work better

### Input Photos
- The system works best with photos where faces are clearly visible
- Handles various lighting conditions and angles
- Can process photos with multiple people (classifies as WithPerson if target is present)
- Works with both individual and group photos

### Borderline Cases
The system handles challenging scenarios:
- **Partial faces**: May classify as WithPerson if enough facial features are visible
- **Masks/Sunglasses**: Depends on how much of the face is obscured
- **Side profiles**: May work if sufficient facial features are visible
- **Low quality images**: May have reduced accuracy

## Troubleshooting

### Common Issues

1. **"No face found in reference image"**
   - Ensure the reference photo contains a clear, visible face
   - Try a different reference photo with better lighting/angle

2. **Low accuracy results**
   - Use a higher quality reference photo
   - Ensure the reference photo shows the person's face clearly
   - Consider using multiple reference photos for better accuracy

3. **Installation issues**
   - Make sure you have Python 3.7+ installed
   - Install dependencies: `pip install -r requirements.txt`
   - On some systems, you may need to install additional system dependencies

### Performance Notes

- Processing time depends on the number and size of images
- Larger images take longer to process
- The system processes images sequentially for reliability
- Consider organizing photos in smaller batches for very large collections

## Technical Details

- **Face Recognition Library**: Uses `face_recognition` library (based on dlib)
- **Image Processing**: OpenCV and PIL for image handling
- **Face Detection**: HOG-based face detection
- **Face Encoding**: 128-dimensional face encodings for comparison
- **Distance Metric**: Euclidean distance for face similarity

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.
