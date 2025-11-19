#!/usr/bin/env python3
"""
Script to download, verify, and extract the Oil Palm Fruit Ripeness dataset from Google Drive.
"""

import os
import sys
import zipfile
import hashlib
from pathlib import Path
import subprocess


def print_section(title):
    """Print a formatted section header."""
    print(f"\n{'='*70}")
    print(f" {title}")
    print(f"{'='*70}\n")


def install_gdown():
    """Install gdown library if not already installed."""
    print_section("Installing gdown library")
    try:
        import gdown
        print("✓ gdown is already installed")
        return True
    except ImportError:
        print("Installing gdown...")
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "gdown"],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print("✓ gdown installed successfully")
            return True
        else:
            print(f"✗ Failed to install gdown: {result.stderr}")
            return False


def download_from_google_drive(url, output_file):
    """Download file from Google Drive using gdown."""
    print_section("Downloading Dataset from Google Drive")

    try:
        import gdown

        # Extract file ID from the URL
        file_id = url.split('/d/')[1].split('/')[0]
        download_url = f"https://drive.google.com/uc?id={file_id}"

        print(f"Source: {url}")
        print(f"Output: {output_file}")
        print(f"File ID: {file_id}")
        print("\nDownloading... This may take a few minutes depending on file size.\n")

        # Download the file
        gdown.download(download_url, output_file, quiet=False)

        if os.path.exists(output_file):
            file_size = os.path.getsize(output_file)
            file_size_mb = file_size / (1024 * 1024)
            print(f"\n✓ Download completed successfully!")
            print(f"  File size: {file_size_mb:.2f} MB ({file_size:,} bytes)")
            return True
        else:
            print("✗ Download failed - file not found")
            return False

    except Exception as e:
        print(f"✗ Error during download: {str(e)}")
        return False


def verify_zip_file(zip_file):
    """Verify the downloaded zip file is valid."""
    print_section("Verifying ZIP File")

    if not os.path.exists(zip_file):
        print(f"✗ File not found: {zip_file}")
        return False

    try:
        # Check if file is a valid zip
        if not zipfile.is_zipfile(zip_file):
            print("✗ File is not a valid ZIP archive")
            return False

        # Try to open and get file list
        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            file_list = zip_ref.namelist()
            print(f"✓ ZIP file is valid")
            print(f"  Contains {len(file_list)} files/folders")

            # Test the ZIP integrity
            print("\nTesting ZIP integrity...")
            bad_file = zip_ref.testzip()
            if bad_file is not None:
                print(f"✗ Corrupted file found in ZIP: {bad_file}")
                return False

            print("✓ ZIP integrity check passed")

            # Show first few items in the archive
            print(f"\nFirst 10 items in archive:")
            for item in file_list[:10]:
                print(f"  - {item}")
            if len(file_list) > 10:
                print(f"  ... and {len(file_list) - 10} more items")

        return True

    except Exception as e:
        print(f"✗ Error verifying ZIP file: {str(e)}")
        return False


def extract_zip_file(zip_file, extract_to):
    """Extract zip file to specified directory."""
    print_section("Extracting Dataset")

    try:
        # Create extraction directory if it doesn't exist
        os.makedirs(extract_to, exist_ok=True)

        print(f"Extracting to: {extract_to}")
        print("This may take a few minutes...\n")

        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            # Extract all files
            zip_ref.extractall(extract_to)

        print("✓ Extraction completed successfully")
        return True

    except Exception as e:
        print(f"✗ Error extracting ZIP file: {str(e)}")
        return False


def verify_dataset_structure(dataset_dir):
    """Verify the expected dataset structure."""
    print_section("Verifying Dataset Structure")

    dataset_path = Path(dataset_dir)

    if not dataset_path.exists():
        print(f"✗ Dataset directory not found: {dataset_dir}")
        return False

    # Expected structure for oil palm fruit ripeness dataset
    # Typically: dataset/class1/, dataset/class2/, etc.
    # Common classes: Unripe, Underripe, Ripe, Overripe

    print(f"Dataset directory: {dataset_path.absolute()}\n")

    # Get all subdirectories (potential classes)
    subdirs = [d for d in dataset_path.iterdir() if d.is_dir()]

    if not subdirs:
        print("⚠ Warning: No subdirectories found in dataset folder")
        print("  Dataset might be in a nested structure")

        # Check for nested structure
        nested_items = list(dataset_path.iterdir())
        if nested_items:
            print(f"\nContents of {dataset_dir}:")
            for item in nested_items:
                print(f"  - {item.name} ({'dir' if item.is_dir() else 'file'})")
    else:
        print(f"Found {len(subdirs)} class directories:\n")

        total_images = 0
        class_info = []

        for class_dir in sorted(subdirs):
            # Count images in each class (common image extensions)
            image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff'}
            images = [f for f in class_dir.iterdir()
                     if f.is_file() and f.suffix.lower() in image_extensions]

            num_images = len(images)
            total_images += num_images

            class_info.append({
                'name': class_dir.name,
                'count': num_images,
                'path': class_dir
            })

            print(f"  📁 {class_dir.name:20} : {num_images:5} images")

        print(f"\n{'─'*70}")
        print(f"  Total images: {total_images}")
        print(f"{'─'*70}")

        # Check for class balance
        if class_info:
            counts = [c['count'] for c in class_info]
            min_count = min(counts)
            max_count = max(counts)

            print(f"\nDataset balance:")
            print(f"  Minimum images per class: {min_count}")
            print(f"  Maximum images per class: {max_count}")

            if max_count > 0:
                imbalance_ratio = max_count / min_count if min_count > 0 else float('inf')
                print(f"  Imbalance ratio: {imbalance_ratio:.2f}x")

                if imbalance_ratio > 3:
                    print("  ⚠ Dataset is imbalanced (consider data augmentation)")
                else:
                    print("  ✓ Dataset is reasonably balanced")

        # Show sample files from first class
        if class_info:
            first_class = class_info[0]
            sample_files = list(first_class['path'].iterdir())[:5]

            print(f"\nSample files from '{first_class['name']}':")
            for f in sample_files:
                if f.is_file():
                    size_kb = f.stat().st_size / 1024
                    print(f"  - {f.name} ({size_kb:.1f} KB)")

    print("\n✓ Dataset structure verification completed")
    return True


def main():
    """Main execution function."""
    print_section("Oil Palm Fruit Ripeness Dataset Setup")

    # Configuration
    GOOGLE_DRIVE_URL = "https://drive.google.com/file/d/1KWE2In_qXtCcbSG8_gvIEVuwtJO5PPnV/view?usp=drive_link"
    OUTPUT_ZIP = "Dataset.zip"
    EXTRACT_DIR = "dataset"

    # Step 1: Install gdown
    if not install_gdown():
        print("\n✗ Setup failed: Could not install gdown")
        return 1

    # Step 2: Download dataset
    if not download_from_google_drive(GOOGLE_DRIVE_URL, OUTPUT_ZIP):
        print("\n✗ Setup failed: Download error")
        return 1

    # Step 3: Verify ZIP file
    if not verify_zip_file(OUTPUT_ZIP):
        print("\n✗ Setup failed: ZIP verification error")
        return 1

    # Step 4: Extract dataset
    if not extract_zip_file(OUTPUT_ZIP, EXTRACT_DIR):
        print("\n✗ Setup failed: Extraction error")
        return 1

    # Step 5: Verify dataset structure
    if not verify_dataset_structure(EXTRACT_DIR):
        print("\n✗ Setup failed: Structure verification error")
        return 1

    # Success summary
    print_section("Setup Completed Successfully")
    print("✓ Dataset downloaded from Google Drive")
    print("✓ ZIP file verified")
    print("✓ Dataset extracted to 'dataset/' folder")
    print("✓ Dataset structure verified")
    print(f"\nYou can now proceed with training your model!")
    print(f"Dataset location: {Path(EXTRACT_DIR).absolute()}")

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n✗ Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
