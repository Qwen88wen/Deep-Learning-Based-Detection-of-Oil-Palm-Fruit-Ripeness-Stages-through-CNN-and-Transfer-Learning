#!/usr/bin/env python3
"""
Download and setup the Oil Palm Fruit Ripeness Dataset from Google Drive
"""

import os
import sys
import zipfile
import hashlib
from pathlib import Path

def install_gdown():
    """Install gdown if not available"""
    try:
        import gdown
        return True
    except ImportError:
        print("Installing gdown...")
        os.system(f"{sys.executable} -m pip install -q gdown")
        try:
            import gdown
            return True
        except ImportError:
            print("ERROR: Failed to install gdown")
            return False

def download_dataset(file_id, output_path="Dataset.zip"):
    """Download dataset from Google Drive using gdown"""
    import gdown

    url = f"https://drive.google.com/uc?id={file_id}"

    print(f"Downloading dataset from Google Drive...")
    print(f"URL: {url}")
    print(f"Output: {output_path}")

    try:
        gdown.download(url, output_path, quiet=False)
        return True
    except Exception as e:
        print(f"ERROR during download: {e}")
        return False

def verify_zip(zip_path):
    """Verify ZIP file integrity"""
    print(f"\nVerifying ZIP file: {zip_path}")

    if not os.path.exists(zip_path):
        print(f"ERROR: File not found: {zip_path}")
        return False

    file_size = os.path.getsize(zip_path)
    print(f"File size: {file_size:,} bytes ({file_size / (1024**2):.2f} MB)")

    if file_size < 1000:  # Suspiciously small
        print("WARNING: File size is very small, might be an error page")
        return False

    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            print("ZIP file is valid")
            num_files = len(zip_ref.namelist())
            print(f"Contains {num_files} files")
            return True
    except zipfile.BadZipFile:
        print("ERROR: Invalid ZIP file")
        return False

def extract_dataset(zip_path, extract_to="dataset"):
    """Extract dataset ZIP file"""
    print(f"\nExtracting dataset to: {extract_to}/")

    os.makedirs(extract_to, exist_ok=True)

    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to)
        print("Extraction complete!")
        return True
    except Exception as e:
        print(f"ERROR during extraction: {e}")
        return False

def show_dataset_structure(dataset_path="dataset"):
    """Display dataset structure and statistics"""
    print(f"\n{'='*60}")
    print("DATASET STRUCTURE")
    print('='*60)

    if not os.path.exists(dataset_path):
        print(f"ERROR: Dataset path not found: {dataset_path}")
        return

    # Find the actual dataset directory
    dataset_root = Path(dataset_path)

    # Look for Dataset folder or similar
    possible_roots = [
        dataset_root,
        dataset_root / "Dataset",
        dataset_root / "dataset",
    ]

    actual_root = None
    for root in possible_roots:
        if root.exists():
            subdirs = [d for d in root.iterdir() if d.is_dir()]
            if subdirs:
                actual_root = root
                break

    if not actual_root:
        print(f"Dataset extracted to: {dataset_path}/")
        return

    print(f"Dataset root: {actual_root}")
    print()

    # Count files by category
    categories = {}
    total_images = 0

    for item in actual_root.rglob("*"):
        if item.is_file() and item.suffix.lower() in ['.jpg', '.jpeg', '.png']:
            parent = item.parent.name
            categories[parent] = categories.get(parent, 0) + 1
            total_images += 1

    if categories:
        print("Images per category:")
        for category, count in sorted(categories.items()):
            print(f"  {category}: {count} images")
        print(f"\nTotal images: {total_images}")
    else:
        # Just show directory structure
        for item in sorted(actual_root.iterdir()):
            if item.is_dir():
                file_count = len(list(item.rglob("*.*")))
                print(f"  {item.name}/  ({file_count} files)")
            else:
                print(f"  {item.name}")

    print('='*60)

def main():
    """Main execution function"""
    print("="*60)
    print("Oil Palm Fruit Ripeness Dataset - Download & Setup")
    print("="*60)

    # File ID from the Google Drive link
    # https://drive.google.com/file/d/1KWE2In_qXtCcbSG8_gvIEVuwtJO5PPnV/view?usp=drive_link
    FILE_ID = "1KWE2In_qXtCcbSG8_gvIEVuwtJO5PPnV"
    ZIP_PATH = "Dataset.zip"
    DATASET_PATH = "dataset"

    # Step 1: Install gdown
    if not install_gdown():
        sys.exit(1)

    # Step 2: Download dataset
    print(f"\nStep 1: Downloading dataset...")
    if os.path.exists(ZIP_PATH):
        print(f"Found existing {ZIP_PATH}")
        response = input("Re-download? (y/n): ").lower()
        if response == 'y':
            os.remove(ZIP_PATH)
            if not download_dataset(FILE_ID, ZIP_PATH):
                sys.exit(1)
    else:
        if not download_dataset(FILE_ID, ZIP_PATH):
            sys.exit(1)

    # Step 3: Verify ZIP
    print(f"\nStep 2: Verifying ZIP file...")
    if not verify_zip(ZIP_PATH):
        sys.exit(1)

    # Step 4: Extract dataset
    print(f"\nStep 3: Extracting dataset...")
    if os.path.exists(DATASET_PATH):
        print(f"Found existing {DATASET_PATH}/ directory")
        response = input("Re-extract? (y/n): ").lower()
        if response == 'y':
            import shutil
            shutil.rmtree(DATASET_PATH)
            if not extract_dataset(ZIP_PATH, DATASET_PATH):
                sys.exit(1)
    else:
        if not extract_dataset(ZIP_PATH, DATASET_PATH):
            sys.exit(1)

    # Step 5: Show structure
    show_dataset_structure(DATASET_PATH)

    print("\n✓ Dataset setup complete!")
    print(f"  - ZIP file: {ZIP_PATH}")
    print(f"  - Extracted to: {DATASET_PATH}/")

if __name__ == "__main__":
    main()
