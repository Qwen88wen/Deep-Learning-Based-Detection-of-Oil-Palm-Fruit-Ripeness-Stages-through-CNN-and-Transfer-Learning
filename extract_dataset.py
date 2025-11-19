#!/usr/bin/env python3
"""
Dataset Extraction and Verification Script

This script extracts a dataset zip file and verifies its structure
for Oil Palm Fruit Ripeness Detection project.
"""

import argparse
import os
import sys
import zipfile
from pathlib import Path
from typing import Dict, List, Tuple


# Expected folder structure
EXPECTED_FOLDERS = [
    'immature',
    'partiallyripe',
    'fullyripe',
    'overripe',
    'decayed'
]

# Expected annotation files
EXPECTED_ANNOTATION_FILES = [
    'train.txt',
    'val.txt',
    'test.txt'
]

# Image file extensions to count
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff'}


def print_header(text: str) -> None:
    """Print a formatted header."""
    print(f"\n{'=' * 70}")
    print(f" {text}")
    print(f"{'=' * 70}\n")


def print_section(text: str) -> None:
    """Print a formatted section."""
    print(f"\n{'-' * 70}")
    print(f" {text}")
    print(f"{'-' * 70}")


def extract_zip(zip_path: Path, extract_dir: Path) -> bool:
    """
    Extract zip file to specified directory.

    Args:
        zip_path: Path to the zip file
        extract_dir: Directory to extract files to

    Returns:
        True if extraction successful, False otherwise
    """
    try:
        print(f"Extracting: {zip_path}")
        print(f"Target directory: {extract_dir}")

        # Create extract directory if it doesn't exist
        extract_dir.mkdir(parents=True, exist_ok=True)

        # Extract the zip file
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            # Get total number of files
            total_files = len(zip_ref.namelist())
            print(f"Total files in archive: {total_files}")

            # Extract with progress
            for i, file in enumerate(zip_ref.namelist(), 1):
                zip_ref.extract(file, extract_dir)
                if i % 100 == 0 or i == total_files:
                    print(f"Progress: {i}/{total_files} files extracted", end='\r')

            print(f"\nExtraction completed successfully!")
            return True

    except zipfile.BadZipFile:
        print(f"ERROR: {zip_path} is not a valid zip file")
        return False
    except PermissionError:
        print(f"ERROR: Permission denied when accessing {zip_path} or {extract_dir}")
        return False
    except Exception as e:
        print(f"ERROR: Failed to extract zip file: {e}")
        return False


def count_images_in_folder(folder_path: Path) -> int:
    """
    Count image files in a folder.

    Args:
        folder_path: Path to the folder

    Returns:
        Number of image files found
    """
    if not folder_path.exists() or not folder_path.is_dir():
        return 0

    count = 0
    for file in folder_path.iterdir():
        if file.is_file() and file.suffix.lower() in IMAGE_EXTENSIONS:
            count += 1

    return count


def verify_folder_structure(base_dir: Path) -> Tuple[bool, Dict[str, int]]:
    """
    Verify expected folder structure exists.

    Args:
        base_dir: Base directory to check

    Returns:
        Tuple of (success status, dictionary of folder:count)
    """
    print_section("Verifying Folder Structure")

    folder_counts = {}
    all_found = True

    for folder_name in EXPECTED_FOLDERS:
        folder_path = base_dir / folder_name

        if folder_path.exists() and folder_path.is_dir():
            image_count = count_images_in_folder(folder_path)
            folder_counts[folder_name] = image_count
            status = "✓" if image_count > 0 else "⚠"
            print(f"{status} {folder_name:20s} - {image_count:5d} images")
        else:
            folder_counts[folder_name] = 0
            print(f"✗ {folder_name:20s} - NOT FOUND")
            all_found = False

    return all_found, folder_counts


def verify_annotation_files(base_dir: Path) -> Tuple[bool, Dict[str, int]]:
    """
    Verify expected annotation files exist.

    Args:
        base_dir: Base directory to check

    Returns:
        Tuple of (success status, dictionary of file:line_count)
    """
    print_section("Verifying Annotation Files")

    file_line_counts = {}
    all_found = True

    for file_name in EXPECTED_ANNOTATION_FILES:
        file_path = base_dir / file_name

        if file_path.exists() and file_path.is_file():
            try:
                with open(file_path, 'r') as f:
                    line_count = sum(1 for line in f if line.strip())
                file_line_counts[file_name] = line_count
                print(f"✓ {file_name:20s} - {line_count:5d} entries")
            except Exception as e:
                file_line_counts[file_name] = 0
                print(f"⚠ {file_name:20s} - Error reading file: {e}")
        else:
            file_line_counts[file_name] = 0
            print(f"✗ {file_name:20s} - NOT FOUND")
            all_found = False

    return all_found, file_line_counts


def list_all_contents(base_dir: Path) -> None:
    """
    List all folders and files in the base directory.

    Args:
        base_dir: Base directory to list
    """
    print_section("Complete Directory Structure")

    if not base_dir.exists():
        print(f"ERROR: Directory {base_dir} does not exist")
        return

    # Count folders and files
    folder_count = 0
    file_count = 0

    for item in sorted(base_dir.rglob('*')):
        relative_path = item.relative_to(base_dir)

        if item.is_dir():
            folder_count += 1
            files_in_folder = sum(1 for f in item.iterdir() if f.is_file())
            print(f"📁 {relative_path}/ ({files_in_folder} files)")
        elif item.is_file():
            file_count += 1
            size = item.stat().st_size
            size_str = format_size(size)
            print(f"   📄 {relative_path} ({size_str})")

    print(f"\nTotal: {folder_count} folders, {file_count} files")


def format_size(size_bytes: int) -> str:
    """Format bytes to human-readable size."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"


def print_summary_report(folder_counts: Dict[str, int],
                        file_counts: Dict[str, int],
                        dataset_dir: Path) -> None:
    """
    Print a summary report of the dataset.

    Args:
        folder_counts: Dictionary of folder names and image counts
        file_counts: Dictionary of annotation files and line counts
        dataset_dir: Path to dataset directory
    """
    print_header("DATASET SUMMARY REPORT")

    # Calculate totals
    total_images = sum(folder_counts.values())
    total_annotations = sum(file_counts.values())

    print(f"Dataset Location: {dataset_dir.absolute()}")
    print(f"\nRipeness Categories:")
    print(f"{'Category':<20} {'Image Count':>12}")
    print(f"{'-' * 35}")

    for category, count in folder_counts.items():
        percentage = (count / total_images * 100) if total_images > 0 else 0
        print(f"{category:<20} {count:>12,} ({percentage:>5.1f}%)")

    print(f"{'-' * 35}")
    print(f"{'TOTAL IMAGES':<20} {total_images:>12,}")

    print(f"\nAnnotation Files:")
    print(f"{'File':<20} {'Entries':>12}")
    print(f"{'-' * 35}")

    for file_name, count in file_counts.items():
        percentage = (count / total_annotations * 100) if total_annotations > 0 else 0
        print(f"{file_name:<20} {count:>12,} ({percentage:>5.1f}%)")

    print(f"{'-' * 35}")
    print(f"{'TOTAL ANNOTATIONS':<20} {total_annotations:>12,}")

    # Calculate dataset size
    if dataset_dir.exists():
        total_size = sum(f.stat().st_size for f in dataset_dir.rglob('*') if f.is_file())
        print(f"\nDataset Size: {format_size(total_size)}")

    print(f"\n{'=' * 70}")


def main():
    """Main function."""
    parser = argparse.ArgumentParser(
        description='Extract and verify dataset for Oil Palm Fruit Ripeness Detection',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Extract dataset on Windows
  python extract_dataset.py --dataset_path "C:\\Users\\Username\\Downloads\\Dataset.zip"

  # Extract dataset on Linux/Mac
  python extract_dataset.py --dataset_path "/home/user/Downloads/Dataset.zip"

  # Specify custom output directory
  python extract_dataset.py --dataset_path "Dataset.zip" --output_dir "my_dataset"
        """
    )

    parser.add_argument(
        '--dataset_path',
        type=str,
        required=True,
        help='Path to the dataset zip file'
    )

    parser.add_argument(
        '--output_dir',
        type=str,
        default='dataset',
        help='Output directory name (default: dataset)'
    )

    parser.add_argument(
        '--skip_extraction',
        action='store_true',
        help='Skip extraction and only verify existing dataset'
    )

    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Show detailed directory listing'
    )

    args = parser.parse_args()

    # Convert paths to Path objects
    dataset_path = Path(args.dataset_path)
    output_dir = Path(args.output_dir)

    print_header("Dataset Extraction and Verification Tool")

    # Check if dataset path exists
    if not args.skip_extraction:
        if not dataset_path.exists():
            print(f"ERROR: Dataset file not found: {dataset_path}")
            print(f"Please check the path and try again.")
            sys.exit(1)

        if not dataset_path.is_file():
            print(f"ERROR: {dataset_path} is not a file")
            sys.exit(1)

        # Extract the dataset
        print_section("Step 1: Extracting Dataset")
        if not extract_zip(dataset_path, output_dir):
            print("Extraction failed. Exiting.")
            sys.exit(1)
    else:
        print(f"Skipping extraction, verifying existing dataset at: {output_dir}")
        if not output_dir.exists():
            print(f"ERROR: Output directory {output_dir} does not exist")
            sys.exit(1)

    # Verify folder structure
    print_section("Step 2: Verifying Structure")
    folders_ok, folder_counts = verify_folder_structure(output_dir)

    # Verify annotation files
    files_ok, file_counts = verify_annotation_files(output_dir)

    # List all contents if verbose
    if args.verbose:
        list_all_contents(output_dir)

    # Print summary report
    print_summary_report(folder_counts, file_counts, output_dir)

    # Final status
    if folders_ok and files_ok:
        print("\n✓ Dataset verification PASSED - All expected files and folders found!")
        sys.exit(0)
    else:
        print("\n⚠ Dataset verification COMPLETED WITH WARNINGS")
        if not folders_ok:
            print("  - Some expected folders are missing")
        if not files_ok:
            print("  - Some expected annotation files are missing")
        sys.exit(1)


if __name__ == '__main__':
    main()
