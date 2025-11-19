#!/usr/bin/env python3
"""
Oil Palm Fruit Ripeness Detection - Dataset Setup Script
=========================================================

This script sets up the Oil Palm dataset from Mendeley Data.
Dataset: "An Ordinal Dataset for Ripeness Level Classification in Oil Palm Fruit Quality Grading"
Source: Mendeley Data (DOI: 10.17632/424y96m6sw.1)

Usage:
    python setup_dataset.py --zip_path "path/to/Dataset.zip" --output_dir "dataset"
    python setup_dataset.py --zip_path "Dataset.zip" --output_dir "dataset" --verbose
    python setup_dataset.py --output_dir "dataset" --skip-extraction

Author: Oil Palm Detection Team
License: MIT
"""

import os
import sys
import json
import argparse
import zipfile
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from collections import defaultdict
import time


# ============================================================================
# ANSI COLOR CODES (with graceful fallback for systems without color support)
# ============================================================================

class Colors:
    """ANSI color codes for terminal output"""

    # Check if terminal supports colors
    def __init__(self):
        self.enabled = self._supports_color()

    def _supports_color(self) -> bool:
        """Check if the terminal supports color output"""
        # Check if stdout is a TTY
        if not hasattr(sys.stdout, 'isatty') or not sys.stdout.isatty():
            return False

        # Windows color support
        if sys.platform == 'win32':
            try:
                import ctypes
                kernel32 = ctypes.windll.kernel32
                # Enable ANSI escape sequences on Windows 10+
                kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
                return True
            except:
                return False

        # Unix-like systems
        return True

    @property
    def HEADER(self) -> str:
        return '\033[95m' if self.enabled else ''

    @property
    def BLUE(self) -> str:
        return '\033[94m' if self.enabled else ''

    @property
    def CYAN(self) -> str:
        return '\033[96m' if self.enabled else ''

    @property
    def GREEN(self) -> str:
        return '\033[92m' if self.enabled else ''

    @property
    def YELLOW(self) -> str:
        return '\033[93m' if self.enabled else ''

    @property
    def RED(self) -> str:
        return '\033[91m' if self.enabled else ''

    @property
    def BOLD(self) -> str:
        return '\033[1m' if self.enabled else ''

    @property
    def UNDERLINE(self) -> str:
        return '\033[4m' if self.enabled else ''

    @property
    def END(self) -> str:
        return '\033[0m' if self.enabled else ''


# Global color instance
colors = Colors()


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def print_header(message: str):
    """Print a formatted header message"""
    print(f"\n{colors.BOLD}{colors.BLUE}{'=' * 70}{colors.END}")
    print(f"{colors.BOLD}{colors.BLUE}{message.center(70)}{colors.END}")
    print(f"{colors.BOLD}{colors.BLUE}{'=' * 70}{colors.END}\n")


def print_success(message: str):
    """Print a success message with checkmark"""
    checkmark = "✓" if colors.enabled else "[OK]"
    print(f"{colors.GREEN}{checkmark} {message}{colors.END}")


def print_error(message: str):
    """Print an error message with X mark"""
    xmark = "✗" if colors.enabled else "[ERROR]"
    print(f"{colors.RED}{xmark} {message}{colors.END}")


def print_warning(message: str):
    """Print a warning message"""
    warning_symbol = "⚠" if colors.enabled else "[WARNING]"
    print(f"{colors.YELLOW}{warning_symbol} {message}{colors.END}")


def print_info(message: str):
    """Print an info message"""
    print(f"{colors.CYAN}ℹ {message}{colors.END}")


def print_progress(current: int, total: int, prefix: str = '', suffix: str = '', length: int = 50):
    """Print a progress bar"""
    percent = 100 * (current / float(total))
    filled_length = int(length * current // total)
    bar = '█' * filled_length + '-' * (length - filled_length)

    print(f'\r{prefix} |{bar}| {percent:.1f}% {suffix}', end='', flush=True)

    if current == total:
        print()  # New line on completion


def extract_zip_file(zip_path: Path, output_dir: Path, verbose: bool = False) -> bool:
    """
    Extract a ZIP file to the specified output directory

    Args:
        zip_path: Path to the ZIP file
        output_dir: Directory to extract files to
        verbose: Show detailed extraction progress

    Returns:
        True if extraction successful, False otherwise
    """
    try:
        print_info(f"Extracting dataset from: {zip_path}")
        print_info(f"Output directory: {output_dir}")

        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            # Get list of files in the zip
            file_list = zip_ref.namelist()
            total_files = len(file_list)

            if verbose:
                print_info(f"Total files to extract: {total_files}")

            # Extract with progress bar
            for i, file in enumerate(file_list, 1):
                zip_ref.extract(file, output_dir)

                if verbose:
                    print(f"  Extracting: {file}")
                else:
                    print_progress(i, total_files,
                                 prefix='Extracting:',
                                 suffix=f'{i}/{total_files} files')

            print_success(f"Extraction complete! Extracted {total_files} files.")
            return True

    except zipfile.BadZipFile:
        print_error(f"Invalid ZIP file: {zip_path}")
        print_info("Hint: Make sure the file is not corrupted and is a valid ZIP archive")
        return False
    except PermissionError:
        print_error(f"Permission denied: Cannot write to {output_dir}")
        print_info("Hint: Check folder permissions or run with appropriate privileges")
        return False
    except Exception as e:
        print_error(f"Extraction failed: {str(e)}")
        return False


def count_images_in_directory(directory: Path, extensions: List[str] = None) -> int:
    """
    Count the number of image files in a directory

    Args:
        directory: Path to the directory
        extensions: List of valid image extensions (default: jpg, jpeg, png)

    Returns:
        Number of image files found
    """
    if extensions is None:
        extensions = ['.jpg', '.jpeg', '.png', '.bmp']

    count = 0
    if directory.exists() and directory.is_dir():
        for file in directory.iterdir():
            if file.is_file() and file.suffix.lower() in extensions:
                count += 1

    return count


def verify_annotation_file(file_path: Path, verbose: bool = False) -> Tuple[bool, int, List[str]]:
    """
    Verify an annotation file (train.txt, val.txt, test.txt)

    Args:
        file_path: Path to the annotation file
        verbose: Show detailed information

    Returns:
        Tuple of (is_valid, entry_count, error_messages)
    """
    errors = []

    if not file_path.exists():
        errors.append(f"File not found: {file_path}")
        return False, 0, errors

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        # Remove empty lines
        lines = [line.strip() for line in lines if line.strip()]

        if len(lines) == 0:
            errors.append(f"File is empty: {file_path}")
            return False, 0, errors

        if verbose:
            print_info(f"  Found {len(lines)} entries in {file_path.name}")

        return True, len(lines), errors

    except Exception as e:
        errors.append(f"Error reading {file_path}: {str(e)}")
        return False, 0, errors


def verify_dataset_structure(dataset_dir: Path, verbose: bool = False) -> Tuple[bool, Dict]:
    """
    Verify the complete dataset structure

    Args:
        dataset_dir: Path to the dataset directory
        verbose: Show detailed information

    Returns:
        Tuple of (is_valid, statistics_dict)
    """
    print_info("Verifying dataset structure...")

    # Expected class folders
    expected_classes = ['immature', 'partiallyripe', 'fullyripe', 'overripe', 'decayed']

    # Expected annotation files
    expected_annotations = ['train.txt', 'val.txt', 'test.txt']

    stats = {
        'classes': {},
        'annotations': {},
        'total_images': 0,
        'total_annotations': 0,
        'errors': []
    }

    is_valid = True

    # Check if dataset directory exists
    if not dataset_dir.exists():
        print_error(f"Dataset directory not found: {dataset_dir}")
        stats['errors'].append(f"Directory not found: {dataset_dir}")
        return False, stats

    print(f"\n{colors.BOLD}Class Folders:{colors.END}")

    # Verify class folders
    for class_name in expected_classes:
        class_dir = dataset_dir / class_name

        if not class_dir.exists():
            print_error(f"  {class_name:20s} - NOT FOUND")
            stats['errors'].append(f"Missing class folder: {class_name}")
            stats['classes'][class_name] = 0
            is_valid = False
        else:
            image_count = count_images_in_directory(class_dir)

            if image_count == 0:
                print_warning(f"  {class_name:20s} - 0 images (folder is empty)")
                stats['errors'].append(f"Empty class folder: {class_name}")
            else:
                print_success(f"  {class_name:20s} - {image_count:4d} images")

            stats['classes'][class_name] = image_count
            stats['total_images'] += image_count

    print(f"\n{colors.BOLD}Annotation Files:{colors.END}")

    # Verify annotation files
    for annotation_file in expected_annotations:
        file_path = dataset_dir / annotation_file
        is_file_valid, entry_count, errors = verify_annotation_file(file_path, verbose)

        if is_file_valid:
            print_success(f"  {annotation_file:15s} - {entry_count:4d} entries")
            stats['annotations'][annotation_file] = entry_count
            stats['total_annotations'] += entry_count
        else:
            print_error(f"  {annotation_file:15s} - INVALID")
            for error in errors:
                if verbose:
                    print(f"    {colors.RED}↳ {error}{colors.END}")
            stats['annotations'][annotation_file] = 0
            stats['errors'].extend(errors)
            is_valid = False

    return is_valid, stats


def generate_summary_json(stats: Dict, output_path: Path):
    """
    Generate a JSON summary file with dataset statistics

    Args:
        stats: Statistics dictionary
        output_path: Path to save the JSON file
    """
    try:
        summary = {
            'dataset_name': 'Oil Palm Fruit Ripeness Dataset',
            'source': 'Mendeley Data (DOI: 10.17632/424y96m6sw.1)',
            'setup_timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
            'classes': stats['classes'],
            'total_images': stats['total_images'],
            'splits': stats['annotations'],
            'total_annotations': stats['total_annotations'],
            'errors': stats['errors'] if stats['errors'] else None
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=4, ensure_ascii=False)

        print_success(f"Summary saved to: {output_path}")

    except Exception as e:
        print_warning(f"Could not save summary JSON: {str(e)}")


def print_final_summary(stats: Dict):
    """
    Print the final summary report

    Args:
        stats: Statistics dictionary
    """
    print_header("SETUP SUMMARY")

    print(f"{colors.BOLD}Dataset Statistics:{colors.END}")
    print(f"  Total Images:      {colors.BOLD}{stats['total_images']:4d}{colors.END}")
    print(f"  Total Annotations: {colors.BOLD}{stats['total_annotations']:4d}{colors.END}")

    print(f"\n{colors.BOLD}Class Distribution:{colors.END}")
    for class_name, count in stats['classes'].items():
        percentage = (count / stats['total_images'] * 100) if stats['total_images'] > 0 else 0
        bar_length = int(percentage / 2)  # Scale down for display
        bar = '█' * bar_length
        print(f"  {class_name:15s}: {count:4d} ({percentage:5.1f}%) {colors.CYAN}{bar}{colors.END}")

    print(f"\n{colors.BOLD}Data Splits:{colors.END}")
    for split_name, count in stats['annotations'].items():
        percentage = (count / stats['total_annotations'] * 100) if stats['total_annotations'] > 0 else 0
        print(f"  {split_name:10s}: {count:4d} entries ({percentage:5.1f}%)")

    if stats['errors']:
        print(f"\n{colors.BOLD}{colors.RED}Errors/Warnings:{colors.END}")
        for error in stats['errors']:
            print(f"  {colors.RED}• {error}{colors.END}")
    else:
        print(f"\n{colors.GREEN}{colors.BOLD}✓ All checks passed! Dataset is ready for use.{colors.END}")


# ============================================================================
# MAIN FUNCTION
# ============================================================================

def main():
    """Main function to setup the Oil Palm dataset"""

    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description='Setup Oil Palm Fruit Ripeness Detection Dataset',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage
  python setup_dataset.py --zip_path "Dataset.zip" --output_dir "dataset"

  # Verbose output
  python setup_dataset.py --zip_path "Dataset.zip" --output_dir "dataset" --verbose

  # Only verify existing dataset (skip extraction)
  python setup_dataset.py --output_dir "dataset" --skip-extraction

  # Force re-extraction even if dataset exists
  python setup_dataset.py --zip_path "Dataset.zip" --output_dir "dataset" --force

For more information, visit: https://data.mendeley.com/datasets/424y96m6sw/1
        """
    )

    parser.add_argument(
        '--zip_path',
        type=str,
        help='Path to the Dataset.zip file'
    )

    parser.add_argument(
        '--output_dir',
        type=str,
        default='dataset',
        help='Output directory for the extracted dataset (default: dataset)'
    )

    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Show detailed output during extraction and verification'
    )

    parser.add_argument(
        '--skip-extraction',
        action='store_true',
        help='Skip extraction and only verify existing dataset'
    )

    parser.add_argument(
        '--force',
        action='store_true',
        help='Force re-extraction even if dataset directory exists'
    )

    args = parser.parse_args()

    # Convert paths to Path objects
    output_dir = Path(args.output_dir)

    # Print header
    print_header("OIL PALM DATASET SETUP")
    print(f"{colors.BOLD}Dataset:{colors.END} An Ordinal Dataset for Ripeness Level Classification")
    print(f"{colors.BOLD}Source:{colors.END}  Mendeley Data (DOI: 10.17632/424y96m6sw.1)")
    print(f"{colors.BOLD}Classes:{colors.END} immature, partiallyripe, fullyripe, overripe, decayed")
    print()

    # Check if we need to extract
    if not args.skip_extraction:
        # Check if zip_path is provided
        if not args.zip_path:
            print_error("No ZIP file specified!")
            print_info("Use --zip_path to specify the dataset ZIP file")
            print_info("Or use --skip-extraction to only verify an existing dataset")
            print(f"\nExample: python {sys.argv[0]} --zip_path 'Dataset.zip' --output_dir 'dataset'")
            sys.exit(1)

        zip_path = Path(args.zip_path)

        # Check if ZIP file exists
        if not zip_path.exists():
            print_error(f"ZIP file not found: {zip_path}")
            print_info("Please check the file path and try again")
            print_info(f"Current working directory: {os.getcwd()}")
            sys.exit(1)

        # Check if output directory already exists
        if output_dir.exists() and not args.force:
            print_warning(f"Output directory already exists: {output_dir}")

            response = input(f"{colors.YELLOW}Do you want to re-extract? This may overwrite existing files (y/N): {colors.END}")

            if response.lower() not in ['y', 'yes']:
                print_info("Skipping extraction. Proceeding to verification...")
            else:
                args.force = True

        # Create output directory if it doesn't exist
        if not output_dir.exists():
            output_dir.mkdir(parents=True, exist_ok=True)
            print_success(f"Created output directory: {output_dir}")

        # Extract the ZIP file
        if args.force or not output_dir.exists():
            success = extract_zip_file(zip_path, output_dir, args.verbose)

            if not success:
                print_error("Extraction failed! Please check the errors above.")
                sys.exit(1)
    else:
        print_info("Skipping extraction (--skip-extraction flag set)")

        # Check if output directory exists
        if not output_dir.exists():
            print_error(f"Output directory does not exist: {output_dir}")
            print_info("Cannot verify a dataset that hasn't been extracted yet")
            print_info("Remove --skip-extraction flag to extract from ZIP file")
            sys.exit(1)

    # Verify the dataset structure
    # The dataset might be in a subdirectory called "Dataset" inside the output_dir
    dataset_root = output_dir

    # Check if there's a "Dataset" subdirectory (common in ZIP files)
    potential_subdirs = ['Dataset', 'dataset', 'OilPalm', 'oil_palm']
    for subdir in potential_subdirs:
        potential_path = output_dir / subdir
        if potential_path.exists() and potential_path.is_dir():
            # Check if this directory contains our expected classes
            if (potential_path / 'immature').exists() or (potential_path / 'train.txt').exists():
                dataset_root = potential_path
                print_info(f"Dataset found in subdirectory: {subdir}")
                break

    is_valid, stats = verify_dataset_structure(dataset_root, args.verbose)

    # Generate summary JSON
    summary_path = dataset_root / 'dataset_summary.json'
    generate_summary_json(stats, summary_path)

    # Print final summary
    print_final_summary(stats)

    # Exit with appropriate status code
    if is_valid and len(stats['errors']) == 0:
        print(f"\n{colors.GREEN}{colors.BOLD}{'=' * 70}{colors.END}")
        print(f"{colors.GREEN}{colors.BOLD}✓ SETUP COMPLETE! Dataset is ready for training.{colors.END}")
        print(f"{colors.GREEN}{colors.BOLD}{'=' * 70}{colors.END}\n")

        print(f"{colors.CYAN}Next steps:{colors.END}")
        print(f"  1. Review the dataset_summary.json file")
        print(f"  2. Start training your deep learning model")
        print(f"  3. Use train.txt, val.txt, and test.txt for data splits\n")

        sys.exit(0)
    else:
        print(f"\n{colors.YELLOW}{colors.BOLD}{'=' * 70}{colors.END}")
        print(f"{colors.YELLOW}{colors.BOLD}⚠ SETUP COMPLETED WITH WARNINGS{colors.END}")
        print(f"{colors.YELLOW}{colors.BOLD}{'=' * 70}{colors.END}\n")

        print(f"{colors.YELLOW}Please review the errors/warnings above.{colors.END}")
        print(f"{colors.YELLOW}The dataset may not be complete or properly structured.{colors.END}\n")

        sys.exit(1)


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{colors.YELLOW}Operation cancelled by user.{colors.END}")
        sys.exit(130)
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        import traceback
        if '--verbose' in sys.argv:
            traceback.print_exc()
        sys.exit(1)
