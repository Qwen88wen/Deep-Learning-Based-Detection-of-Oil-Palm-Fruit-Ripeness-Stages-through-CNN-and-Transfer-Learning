#!/usr/bin/env python3
"""
Oil Palm Fruit Ripeness Dataset Organization Script

This script organizes the raw dataset into a structured format suitable for
deep learning training with train/val/test splits.

Author: Generated for Oil Palm Ripeness Detection Project
Date: 2025
"""

import argparse
import json
import logging
import shutil
from pathlib import Path
from typing import Dict, List, Tuple
from collections import defaultdict
from datetime import datetime

try:
    from tqdm import tqdm
except ImportError:
    print("Installing tqdm for progress bars...")
    import subprocess
    subprocess.check_call(["pip", "install", "tqdm"])
    from tqdm import tqdm


# Mapping from filename prefixes to source folder names
PREFIX_TO_FOLDER = {
    "Immature": "0Immature",
    "PartiallyRipe": "1PartiallyRipe",
    "FullyRipe": "2FullyRipe",
    "OverRipe": "3OverRipe",
    "Decayed": "4Decayed"
}

# Class name mapping for organized dataset (lowercase, no special chars)
CLASS_NAMES = {
    "0Immature": "immature",
    "1PartiallyRipe": "partiallyripe",
    "2FullyRipe": "fullyripe",
    "3OverRipe": "overripe",
    "4Decayed": "decayed"
}

# Split file mapping
SPLIT_FILES = {
    "train": "Training.txt",
    "val": "Validation.txt",
    "test": "Testing.txt"
}


def setup_logging(verbose: bool = False) -> None:
    """Configure logging settings."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )


def get_source_folder_from_filename(filename: str) -> str:
    """
    Determine the source folder based on the filename prefix.

    Args:
        filename: Image filename (e.g., "Decayed0.jpg")

    Returns:
        Source folder name (e.g., "4Decayed")

    Raises:
        ValueError: If filename prefix doesn't match any known class
    """
    for prefix, folder in PREFIX_TO_FOLDER.items():
        if filename.startswith(prefix):
            return folder

    raise ValueError(f"Unknown filename prefix for: {filename}")


def read_split_file(split_file_path: Path) -> List[str]:
    """
    Read filenames from a split file.

    Args:
        split_file_path: Path to the split file

    Returns:
        List of filenames
    """
    if not split_file_path.exists():
        logging.warning(f"Split file not found: {split_file_path}")
        return []

    with open(split_file_path, 'r', encoding='utf-8') as f:
        filenames = [line.strip() for line in f if line.strip()]

    logging.info(f"Read {len(filenames)} filenames from {split_file_path.name}")
    return filenames


def create_directory_structure(output_dir: Path) -> Dict[str, Dict[str, Path]]:
    """
    Create the organized dataset directory structure.

    Args:
        output_dir: Root output directory

    Returns:
        Dictionary mapping splits and classes to paths
    """
    structure = {}

    for split in SPLIT_FILES.keys():
        structure[split] = {}
        split_dir = output_dir / split
        split_dir.mkdir(parents=True, exist_ok=True)

        for class_folder, class_name in CLASS_NAMES.items():
            class_dir = split_dir / class_name
            class_dir.mkdir(parents=True, exist_ok=True)
            structure[split][class_folder] = class_dir
            logging.debug(f"Created directory: {class_dir}")

    logging.info(f"Created directory structure at: {output_dir}")
    return structure


def copy_images(
    source_dir: Path,
    output_structure: Dict[str, Dict[str, Path]],
    split_files_dir: Path
) -> Dict[str, Dict[str, int]]:
    """
    Copy images from source to organized structure.

    Args:
        source_dir: Source directory containing Images folder
        output_structure: Dictionary of output paths
        split_files_dir: Directory containing split files

    Returns:
        Statistics dictionary with copy results
    """
    images_dir = source_dir / "Images"
    stats = defaultdict(lambda: defaultdict(int))
    errors = []

    # Process each split
    for split_name, split_file in SPLIT_FILES.items():
        split_file_path = split_files_dir / split_file
        filenames = read_split_file(split_file_path)

        if not filenames:
            logging.warning(f"No files to process for {split_name} split")
            continue

        logging.info(f"\nProcessing {split_name} split ({len(filenames)} images)...")

        # Copy each file with progress bar
        for filename in tqdm(filenames, desc=f"Copying {split_name}", unit="img"):
            try:
                # Determine source folder
                source_folder = get_source_folder_from_filename(filename)
                source_path = images_dir / source_folder / filename

                # Determine destination
                dest_dir = output_structure[split_name][source_folder]
                dest_path = dest_dir / filename

                # Check if source exists
                if not source_path.exists():
                    errors.append(f"Source not found: {source_path}")
                    logging.debug(f"Skipping missing file: {filename}")
                    continue

                # Copy file
                shutil.copy2(source_path, dest_path)
                stats[split_name][source_folder] += 1

            except Exception as e:
                error_msg = f"Error copying {filename}: {str(e)}"
                errors.append(error_msg)
                logging.debug(error_msg)

    # Report errors if any
    if errors:
        logging.warning(f"\nEncountered {len(errors)} errors during copying")
        if len(errors) <= 10:
            for error in errors:
                logging.warning(f"  - {error}")
        else:
            for error in errors[:5]:
                logging.warning(f"  - {error}")
            logging.warning(f"  ... and {len(errors) - 5} more errors")

    return dict(stats)


def calculate_statistics(stats: Dict[str, Dict[str, int]]) -> Dict:
    """
    Calculate comprehensive dataset statistics.

    Args:
        stats: Dictionary with copy statistics

    Returns:
        Dictionary with detailed statistics
    """
    # Per-split statistics
    split_stats = {}
    for split, class_counts in stats.items():
        total = sum(class_counts.values())
        split_stats[split] = {
            "total": total,
            "classes": {
                CLASS_NAMES[cls]: count
                for cls, count in class_counts.items()
            }
        }

    # Overall class distribution
    class_totals = defaultdict(int)
    for split_data in stats.values():
        for class_folder, count in split_data.items():
            class_name = CLASS_NAMES[class_folder]
            class_totals[class_name] += count

    total_images = sum(class_totals.values())

    # Class distribution percentages
    class_distribution = {
        class_name: {
            "count": count,
            "percentage": round((count / total_images * 100), 2) if total_images > 0 else 0
        }
        for class_name, count in sorted(class_totals.items())
    }

    # Balance analysis
    counts = list(class_totals.values())
    max_count = max(counts) if counts else 0
    min_count = min(counts) if counts else 0
    avg_count = sum(counts) / len(counts) if counts else 0
    imbalance_ratio = max_count / min_count if min_count > 0 else 0

    balance_analysis = {
        "max_class_count": max_count,
        "min_class_count": min_count,
        "avg_class_count": round(avg_count, 2),
        "imbalance_ratio": round(imbalance_ratio, 2),
        "is_balanced": imbalance_ratio < 2.0  # Consider balanced if ratio < 2
    }

    return {
        "total_images": total_images,
        "splits": split_stats,
        "class_distribution": class_distribution,
        "balance_analysis": balance_analysis,
        "timestamp": datetime.now().isoformat()
    }


def save_metadata(output_dir: Path, statistics: Dict) -> None:
    """
    Save dataset metadata and statistics to JSON file.

    Args:
        output_dir: Output directory
        statistics: Statistics dictionary
    """
    metadata = {
        "dataset_name": "Oil Palm Fruit Ripeness Dataset",
        "version": "1.0",
        "description": "Organized dataset for deep learning-based detection of oil palm fruit ripeness stages",
        "classes": list(CLASS_NAMES.values()),
        "num_classes": len(CLASS_NAMES),
        "splits": list(SPLIT_FILES.keys()),
        "statistics": statistics,
        "organization": {
            "structure": "split/class/images",
            "split_dirs": list(SPLIT_FILES.keys()),
            "class_dirs": list(CLASS_NAMES.values())
        }
    }

    metadata_path = output_dir / "dataset_info.json"
    with open(metadata_path, 'w', encoding='utf-8') as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)

    logging.info(f"\nMetadata saved to: {metadata_path}")


def print_summary(statistics: Dict) -> None:
    """
    Print a formatted summary of the dataset organization.

    Args:
        statistics: Statistics dictionary
    """
    print("\n" + "="*70)
    print("DATASET ORGANIZATION SUMMARY".center(70))
    print("="*70)

    # Overall statistics
    print(f"\nTotal Images: {statistics['total_images']}")

    # Per-split breakdown
    print("\n📊 Split Distribution:")
    print("-" * 70)
    for split, data in statistics['splits'].items():
        print(f"\n{split.upper()}:")
        print(f"  Total: {data['total']} images")
        print(f"  Classes:")
        for class_name, count in data['classes'].items():
            percentage = (count / data['total'] * 100) if data['total'] > 0 else 0
            bar_length = int(percentage / 2)
            bar = "█" * bar_length
            print(f"    {class_name:15s}: {count:4d} ({percentage:5.1f}%) {bar}")

    # Class distribution
    print("\n📈 Overall Class Distribution:")
    print("-" * 70)
    for class_name, data in sorted(statistics['class_distribution'].items()):
        count = data['count']
        percentage = data['percentage']
        bar_length = int(percentage / 2)
        bar = "█" * bar_length
        print(f"  {class_name:15s}: {count:4d} ({percentage:5.1f}%) {bar}")

    # Balance analysis
    print("\n⚖️  Balance Analysis:")
    print("-" * 70)
    balance = statistics['balance_analysis']
    print(f"  Maximum class count: {balance['max_class_count']}")
    print(f"  Minimum class count: {balance['min_class_count']}")
    print(f"  Average class count: {balance['avg_class_count']}")
    print(f"  Imbalance ratio:     {balance['imbalance_ratio']:.2f}")
    print(f"  Status:              {'✓ Balanced' if balance['is_balanced'] else '⚠ Imbalanced'}")

    if not balance['is_balanced']:
        print("\n  Note: Consider using class weights or data augmentation for imbalanced classes")

    print("\n" + "="*70)


def verify_organization(output_dir: Path, statistics: Dict) -> bool:
    """
    Verify that the organization was successful.

    Args:
        output_dir: Output directory
        statistics: Statistics dictionary

    Returns:
        True if verification passed, False otherwise
    """
    logging.info("\n🔍 Verifying organization...")

    issues = []

    # Check if all expected directories exist
    for split in SPLIT_FILES.keys():
        split_dir = output_dir / split
        if not split_dir.exists():
            issues.append(f"Missing split directory: {split}")
            continue

        for class_name in CLASS_NAMES.values():
            class_dir = split_dir / class_name
            if not class_dir.exists():
                issues.append(f"Missing class directory: {split}/{class_name}")

    # Check if image counts match
    expected_total = statistics['total_images']
    actual_total = 0

    for split, data in statistics['splits'].items():
        actual_total += data['total']

    if actual_total != expected_total:
        issues.append(f"Image count mismatch: expected {expected_total}, got {actual_total}")

    # Report results
    if issues:
        logging.error("❌ Verification failed with the following issues:")
        for issue in issues:
            logging.error(f"  - {issue}")
        return False
    else:
        logging.info("✓ Verification passed - all files organized successfully")
        return True


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(
        description="Organize Oil Palm Fruit Ripeness Dataset",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python organize_dataset.py --source dataset/Dataset --output organized_dataset
  python organize_dataset.py --source dataset/Dataset --output organized_dataset --verbose
        """
    )

    parser.add_argument(
        "--source",
        type=str,
        required=True,
        help="Source directory containing Images/ and Train_val_test_split/ folders"
    )

    parser.add_argument(
        "--output",
        type=str,
        required=True,
        help="Output directory for organized dataset"
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )

    parser.add_argument(
        "--no-verify",
        action="store_true",
        help="Skip verification step"
    )

    args = parser.parse_args()

    # Setup
    setup_logging(args.verbose)

    # Convert to Path objects (cross-platform)
    source_dir = Path(args.source).resolve()
    output_dir = Path(args.output).resolve()

    logging.info(f"Source directory: {source_dir}")
    logging.info(f"Output directory: {output_dir}")

    # Validate source directory
    images_dir = source_dir / "Images"
    split_dir = source_dir / "Train_val_test_split"

    if not source_dir.exists():
        logging.error(f"❌ Source directory does not exist: {source_dir}")
        return 1

    if not images_dir.exists():
        logging.error(f"❌ Images directory not found: {images_dir}")
        return 1

    if not split_dir.exists():
        logging.error(f"❌ Split files directory not found: {split_dir}")
        return 1

    # Create output directory structure
    logging.info("\n📁 Creating directory structure...")
    output_structure = create_directory_structure(output_dir)

    # Copy images
    logging.info("\n📋 Copying images...")
    stats = copy_images(source_dir, output_structure, split_dir)

    # Calculate statistics
    logging.info("\n📊 Calculating statistics...")
    statistics = calculate_statistics(stats)

    # Save metadata
    save_metadata(output_dir, statistics)

    # Print summary
    print_summary(statistics)

    # Verify organization
    if not args.no_verify:
        if not verify_organization(output_dir, statistics):
            logging.warning("⚠️  Verification found issues, please review")
            return 1

    # Success
    print(f"\n✅ Dataset organization complete!")
    print(f"📂 Output location: {output_dir}")
    print(f"📄 Metadata file: {output_dir / 'dataset_info.json'}")
    print("\n🚀 Ready for model training!")

    return 0


if __name__ == "__main__":
    exit(main())
