#!/usr/bin/env python3
"""
Oil Palm Fruit Ripeness Detection - Dataset Setup Script

This script extracts and verifies the dataset from Dataset.zip file.
It checks for proper structure, counts images, and generates statistics.

Author: Oil Palm Ripeness Detection Project
License: MIT
"""

import os
import sys
import json
import zipfile
from pathlib import Path
from collections import defaultdict
from datetime import datetime


# ANSI color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def print_header(message):
    """Print a formatted header message."""
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{message:^70}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'='*70}{Colors.ENDC}\n")


def print_success(message):
    """Print a success message."""
    print(f"{Colors.OKGREEN}✓ {message}{Colors.ENDC}")


def print_info(message):
    """Print an info message."""
    print(f"{Colors.OKCYAN}ℹ {message}{Colors.ENDC}")


def print_warning(message):
    """Print a warning message."""
    print(f"{Colors.WARNING}⚠ {message}{Colors.ENDC}")


def print_error(message):
    """Print an error message."""
    print(f"{Colors.FAIL}✗ {message}{Colors.ENDC}")


def check_dataset_zip(zip_path):
    """
    Check if Dataset.zip file exists.

    Args:
        zip_path (Path): Path to the Dataset.zip file

    Returns:
        bool: True if file exists, False otherwise
    """
    print_info(f"Checking for Dataset.zip at: {zip_path}")

    if not zip_path.exists():
        print_error(f"Dataset.zip not found at {zip_path}")
        print_info("Please ensure Dataset.zip is in the project root directory")
        return False

    # Get file size
    file_size_mb = zip_path.stat().st_size / (1024 * 1024)
    print_success(f"Found Dataset.zip ({file_size_mb:.2f} MB)")
    return True


def extract_dataset(zip_path, extract_to):
    """
    Extract the dataset zip file.

    Args:
        zip_path (Path): Path to the Dataset.zip file
        extract_to (Path): Directory to extract to

    Returns:
        bool: True if extraction successful, False otherwise
    """
    print_info(f"Extracting dataset to: {extract_to}")

    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            # Get total number of files
            file_list = zip_ref.namelist()
            total_files = len(file_list)

            print_info(f"Found {total_files} files in archive")
            print_info("Extracting... (this may take a few minutes)")

            # Extract with progress indication
            for i, file in enumerate(file_list, 1):
                zip_ref.extract(file, extract_to)
                # Show progress every 100 files
                if i % 100 == 0 or i == total_files:
                    progress = (i / total_files) * 100
                    print(f"  Progress: {i}/{total_files} files ({progress:.1f}%)", end='\r')

            print()  # New line after progress
            print_success(f"Successfully extracted {total_files} files")
            return True

    except zipfile.BadZipFile:
        print_error("Dataset.zip appears to be corrupted")
        return False
    except Exception as e:
        print_error(f"Error during extraction: {str(e)}")
        return False


def find_dataset_root(base_path):
    """
    Find the actual dataset root directory (handles nested structures).

    Args:
        base_path (Path): Base extraction path

    Returns:
        Path: Path to dataset root, or None if not found
    """
    # Check if class folders are directly in base_path
    expected_classes = ['immature', 'partiallyripe', 'fullyripe', 'overripe', 'decayed']

    # Check current level
    current_classes = [d.name for d in base_path.iterdir() if d.is_dir()]
    if any(cls in current_classes for cls in expected_classes):
        return base_path

    # Check one level deep
    for subdir in base_path.iterdir():
        if subdir.is_dir():
            subdir_classes = [d.name for d in subdir.iterdir() if d.is_dir()]
            if any(cls in subdir_classes for cls in expected_classes):
                return subdir

    return None


def verify_class_folders(dataset_path):
    """
    Verify that all expected class folders exist.

    Args:
        dataset_path (Path): Path to dataset directory

    Returns:
        tuple: (bool, list) - Success status and list of found classes
    """
    print_info("Verifying class folders...")

    expected_classes = ['immature', 'partiallyripe', 'fullyripe', 'overripe', 'decayed']
    found_classes = []

    for class_name in expected_classes:
        class_path = dataset_path / class_name
        if class_path.exists() and class_path.is_dir():
            print_success(f"Found class folder: {class_name}")
            found_classes.append(class_name)
        else:
            print_warning(f"Missing class folder: {class_name}")

    all_found = len(found_classes) == len(expected_classes)

    if all_found:
        print_success("All 5 class folders verified!")
    else:
        print_warning(f"Found {len(found_classes)}/{len(expected_classes)} class folders")

    return all_found, found_classes


def count_images_in_class(class_path):
    """
    Count image files in a class folder.

    Args:
        class_path (Path): Path to class folder

    Returns:
        int: Number of image files
    """
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif'}

    count = 0
    for file in class_path.iterdir():
        if file.is_file() and file.suffix.lower() in image_extensions:
            count += 1

    return count


def analyze_dataset(dataset_path, found_classes):
    """
    Analyze the dataset and count images in each class.

    Args:
        dataset_path (Path): Path to dataset directory
        found_classes (list): List of class folder names

    Returns:
        dict: Statistics about the dataset
    """
    print_info("Analyzing dataset structure...")

    stats = {
        'classes': {},
        'total_images': 0,
        'annotation_files': {}
    }

    # Count images per class
    print_info("\nImage counts by class:")
    for class_name in found_classes:
        class_path = dataset_path / class_name
        count = count_images_in_class(class_path)
        stats['classes'][class_name] = count
        stats['total_images'] += count
        print(f"  {class_name:15s}: {count:5d} images")

    print_success(f"\nTotal images: {stats['total_images']}")

    return stats


def verify_annotation_files(dataset_path):
    """
    Verify annotation files (train.txt, val.txt, test.txt).

    Args:
        dataset_path (Path): Path to dataset directory

    Returns:
        dict: Information about annotation files
    """
    print_info("\nVerifying annotation files...")

    annotation_files = ['train.txt', 'val.txt', 'test.txt']
    annotation_info = {}

    for filename in annotation_files:
        file_path = dataset_path / filename

        if file_path.exists():
            # Count lines in file
            with open(file_path, 'r') as f:
                lines = f.readlines()
                line_count = len([line for line in lines if line.strip()])

            annotation_info[filename] = {
                'exists': True,
                'samples': line_count
            }
            print_success(f"Found {filename} ({line_count} samples)")
        else:
            annotation_info[filename] = {
                'exists': False,
                'samples': 0
            }
            print_warning(f"Missing {filename}")

    return annotation_info


def generate_summary(dataset_path, stats, annotation_info):
    """
    Generate a JSON summary file with dataset statistics.

    Args:
        dataset_path (Path): Path to dataset directory
        stats (dict): Dataset statistics
        annotation_info (dict): Annotation file information

    Returns:
        bool: True if successful, False otherwise
    """
    print_info("\nGenerating dataset summary...")

    summary = {
        'dataset_name': 'Oil Palm Fruit Ripeness Dataset',
        'generated_at': datetime.now().isoformat(),
        'dataset_path': str(dataset_path.absolute()),
        'statistics': {
            'total_images': stats['total_images'],
            'num_classes': len(stats['classes']),
            'classes': stats['classes']
        },
        'annotation_files': annotation_info,
        'class_distribution': {}
    }

    # Calculate class distribution percentages
    if stats['total_images'] > 0:
        for class_name, count in stats['classes'].items():
            percentage = (count / stats['total_images']) * 100
            summary['class_distribution'][class_name] = {
                'count': count,
                'percentage': round(percentage, 2)
            }

    # Save to JSON file
    summary_path = dataset_path / 'dataset_summary.json'

    try:
        with open(summary_path, 'w') as f:
            json.dump(summary, f, indent=2)

        print_success(f"Summary saved to: {summary_path}")
        return True
    except Exception as e:
        print_error(f"Failed to save summary: {str(e)}")
        return False


def print_final_report(stats, annotation_info):
    """
    Print a final report of the dataset setup.

    Args:
        stats (dict): Dataset statistics
        annotation_info (dict): Annotation file information
    """
    print_header("DATASET SETUP COMPLETE")

    print(f"{Colors.BOLD}Dataset Summary:{Colors.ENDC}")
    print(f"  Total Images: {Colors.OKGREEN}{stats['total_images']}{Colors.ENDC}")
    print(f"  Classes: {Colors.OKGREEN}{len(stats['classes'])}{Colors.ENDC}")

    print(f"\n{Colors.BOLD}Class Distribution:{Colors.ENDC}")
    if stats['total_images'] > 0:
        for class_name, count in sorted(stats['classes'].items(), key=lambda x: x[1], reverse=True):
            percentage = (count / stats['total_images']) * 100
            bar_length = int(percentage / 2)  # Scale to fit terminal
            bar = '█' * bar_length
            print(f"  {class_name:15s}: {count:5d} ({percentage:5.1f}%) {Colors.OKGREEN}{bar}{Colors.ENDC}")

    print(f"\n{Colors.BOLD}Annotation Files:{Colors.ENDC}")
    for filename, info in annotation_info.items():
        if info['exists']:
            print(f"  {Colors.OKGREEN}✓{Colors.ENDC} {filename:12s}: {info['samples']} samples")
        else:
            print(f"  {Colors.WARNING}✗{Colors.ENDC} {filename:12s}: Not found")

    print(f"\n{Colors.BOLD}Next Steps:{Colors.ENDC}")
    print(f"  1. Review dataset_summary.json for detailed statistics")
    print(f"  2. Check DATASET_INFO.md for dataset documentation")
    print(f"  3. Start training your model!")

    print(f"\n{Colors.OKGREEN}{Colors.BOLD}Ready to begin! 🌴{Colors.ENDC}\n")


def main():
    """Main execution function."""
    print_header("Oil Palm Fruit Ripeness Detection")
    print_header("Dataset Setup Script")

    # Define paths
    project_root = Path(__file__).parent.parent
    zip_path = project_root / 'Dataset.zip'
    extract_base = project_root / 'dataset'

    print_info(f"Project root: {project_root}")

    # Step 1: Check if Dataset.zip exists
    if not check_dataset_zip(zip_path):
        print_error("\nSetup failed: Dataset.zip not found")
        print_info("\nPlease download the dataset and place Dataset.zip in the project root")
        sys.exit(1)

    # Step 2: Create dataset directory
    print_info(f"\nCreating dataset directory: {extract_base}")
    extract_base.mkdir(exist_ok=True)
    print_success("Dataset directory ready")

    # Step 3: Extract dataset
    print_header("Extracting Dataset")

    # Check if already extracted
    if any(extract_base.iterdir()):
        print_warning("Dataset directory is not empty")
        response = input("Do you want to re-extract? This will overwrite existing files. (y/N): ")
        if response.lower() != 'y':
            print_info("Skipping extraction, using existing files")
        else:
            if not extract_dataset(zip_path, extract_base):
                print_error("\nSetup failed during extraction")
                sys.exit(1)
    else:
        if not extract_dataset(zip_path, extract_base):
            print_error("\nSetup failed during extraction")
            sys.exit(1)

    # Step 4: Find dataset root (handle nested directories)
    print_header("Locating Dataset Files")
    dataset_path = find_dataset_root(extract_base)

    if dataset_path is None:
        print_error("Could not locate dataset class folders")
        print_info("Please check the extracted files manually")
        sys.exit(1)

    if dataset_path != extract_base:
        print_info(f"Dataset found in subdirectory: {dataset_path.relative_to(project_root)}")
    else:
        print_info(f"Dataset found at: {dataset_path.relative_to(project_root)}")

    # Step 5: Verify class folders
    print_header("Verifying Dataset Structure")
    all_found, found_classes = verify_class_folders(dataset_path)

    if not found_classes:
        print_error("\nNo class folders found!")
        sys.exit(1)

    # Step 6: Analyze dataset
    print_header("Analyzing Dataset")
    stats = analyze_dataset(dataset_path, found_classes)

    # Step 7: Verify annotation files
    annotation_info = verify_annotation_files(dataset_path)

    # Step 8: Generate summary
    print_header("Generating Summary")
    generate_summary(dataset_path, stats, annotation_info)

    # Step 9: Print final report
    print_final_report(stats, annotation_info)

    print_success("Dataset setup completed successfully!")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print_error("\n\nSetup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print_error(f"\n\nUnexpected error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
