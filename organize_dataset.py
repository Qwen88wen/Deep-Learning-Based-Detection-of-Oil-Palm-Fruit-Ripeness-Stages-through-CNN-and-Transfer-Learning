#!/usr/bin/env python3
"""
Dataset Organization Script for Oil Palm Fruit Ripeness Detection
This script organizes images into train/validation/test splits for deep learning
"""

import os
import shutil
import random
from pathlib import Path
from typing import List, Tuple
import argparse


class DatasetOrganizer:
    """Organizes dataset into train/validation/test splits"""

    def __init__(self, source_dir: str, output_dir: str,
                 train_ratio: float = 0.7,
                 val_ratio: float = 0.15,
                 test_ratio: float = 0.15,
                 seed: int = 42):
        """
        Initialize the dataset organizer

        Args:
            source_dir: Path to source directory containing images
            output_dir: Path to output directory for organized dataset
            train_ratio: Proportion of data for training (default: 0.7)
            val_ratio: Proportion of data for validation (default: 0.15)
            test_ratio: Proportion of data for testing (default: 0.15)
            seed: Random seed for reproducibility (default: 42)
        """
        self.source_dir = Path(source_dir)
        self.output_dir = Path(output_dir)
        self.train_ratio = train_ratio
        self.val_ratio = val_ratio
        self.test_ratio = test_ratio
        self.seed = seed

        # Validate ratios
        if not abs(train_ratio + val_ratio + test_ratio - 1.0) < 1e-6:
            raise ValueError("Train, validation, and test ratios must sum to 1.0")

        # Set random seed
        random.seed(self.seed)

        # Supported image extensions
        self.image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tif', '.tiff'}

        # Default ripeness categories
        self.categories = ['unripe', 'underripe', 'ripe', 'overripe']

    def get_image_files(self, directory: Path) -> List[Path]:
        """
        Get all image files from a directory

        Args:
            directory: Directory to search for images

        Returns:
            List of image file paths
        """
        image_files = []
        for ext in self.image_extensions:
            image_files.extend(directory.glob(f'*{ext}'))
            image_files.extend(directory.glob(f'*{ext.upper()}'))
        return sorted(image_files)

    def split_data(self, files: List[Path]) -> Tuple[List[Path], List[Path], List[Path]]:
        """
        Split files into train, validation, and test sets

        Args:
            files: List of file paths to split

        Returns:
            Tuple of (train_files, val_files, test_files)
        """
        # Shuffle files
        files_copy = files.copy()
        random.shuffle(files_copy)

        # Calculate split indices
        total = len(files_copy)
        train_idx = int(total * self.train_ratio)
        val_idx = train_idx + int(total * self.val_ratio)

        # Split the data
        train_files = files_copy[:train_idx]
        val_files = files_copy[train_idx:val_idx]
        test_files = files_copy[val_idx:]

        return train_files, val_files, test_files

    def create_directory_structure(self, categories: List[str] = None):
        """
        Create the directory structure for organized dataset

        Args:
            categories: List of category names (default: uses self.categories)
        """
        if categories is None:
            categories = self.categories

        for split in ['train', 'val', 'test']:
            for category in categories:
                dir_path = self.output_dir / split / category
                dir_path.mkdir(parents=True, exist_ok=True)

    def copy_files(self, files: List[Path], split: str, category: str,
                   move: bool = False):
        """
        Copy or move files to the appropriate directory

        Args:
            files: List of files to copy/move
            split: Split name (train/val/test)
            category: Category name
            move: If True, move files instead of copying
        """
        dest_dir = self.output_dir / split / category

        for i, file_path in enumerate(files):
            dest_path = dest_dir / file_path.name

            # Handle duplicate filenames
            if dest_path.exists():
                stem = file_path.stem
                ext = file_path.suffix
                counter = 1
                while dest_path.exists():
                    dest_path = dest_dir / f"{stem}_{counter}{ext}"
                    counter += 1

            try:
                if move:
                    shutil.move(str(file_path), str(dest_path))
                else:
                    shutil.copy2(str(file_path), str(dest_path))

                if (i + 1) % 100 == 0:
                    print(f"  Processed {i + 1}/{len(files)} files...")

            except Exception as e:
                print(f"Error processing {file_path}: {e}")

    def organize_by_category(self, move: bool = False):
        """
        Organize dataset when images are already categorized in subdirectories

        Args:
            move: If True, move files instead of copying
        """
        # Auto-detect categories from subdirectories
        categories = [d.name for d in self.source_dir.iterdir() if d.is_dir()]

        if not categories:
            raise ValueError(f"No subdirectories found in {self.source_dir}")

        print(f"Found categories: {categories}")
        self.categories = categories

        # Create directory structure
        self.create_directory_structure(categories)

        # Process each category
        for category in categories:
            print(f"\nProcessing category: {category}")
            category_dir = self.source_dir / category

            # Get all images in this category
            image_files = self.get_image_files(category_dir)
            print(f"  Found {len(image_files)} images")

            if not image_files:
                print(f"  Warning: No images found in {category_dir}")
                continue

            # Split the data
            train_files, val_files, test_files = self.split_data(image_files)

            print(f"  Train: {len(train_files)}, Val: {len(val_files)}, Test: {len(test_files)}")

            # Copy files to appropriate directories
            print(f"  Copying to train...")
            self.copy_files(train_files, 'train', category, move)

            print(f"  Copying to val...")
            self.copy_files(val_files, 'val', category, move)

            print(f"  Copying to test...")
            self.copy_files(test_files, 'test', category, move)

        print("\nDataset organization complete!")

    def organize_flat(self, categories: List[str] = None, move: bool = False):
        """
        Organize dataset when all images are in a single directory
        Requires manual categorization or filename patterns

        Args:
            categories: List of category names
            move: If True, move files instead of copying
        """
        if categories is None:
            categories = self.categories

        # Create directory structure
        self.create_directory_structure(categories)

        # Get all images
        all_images = self.get_image_files(self.source_dir)
        print(f"Found {len(all_images)} total images")

        # Group images by category based on filename patterns
        categorized_images = {cat: [] for cat in categories}
        uncategorized = []

        for img in all_images:
            categorized = False
            for category in categories:
                # Check if category name appears in filename (case-insensitive)
                if category.lower() in img.stem.lower():
                    categorized_images[category].append(img)
                    categorized = True
                    break

            if not categorized:
                uncategorized.append(img)

        if uncategorized:
            print(f"\nWarning: {len(uncategorized)} images could not be categorized")
            print("First 5 uncategorized files:")
            for img in uncategorized[:5]:
                print(f"  {img.name}")

        # Process each category
        for category in categories:
            images = categorized_images[category]
            if not images:
                print(f"\nNo images found for category: {category}")
                continue

            print(f"\nProcessing category: {category}")
            print(f"  Found {len(images)} images")

            # Split the data
            train_files, val_files, test_files = self.split_data(images)
            print(f"  Train: {len(train_files)}, Val: {len(val_files)}, Test: {len(test_files)}")

            # Copy files
            print(f"  Copying to train...")
            self.copy_files(train_files, 'train', category, move)

            print(f"  Copying to val...")
            self.copy_files(val_files, 'val', category, move)

            print(f"  Copying to test...")
            self.copy_files(test_files, 'test', category, move)

        print("\nDataset organization complete!")

    def print_summary(self):
        """Print summary of organized dataset"""
        print("\n" + "="*60)
        print("Dataset Organization Summary")
        print("="*60)

        for split in ['train', 'val', 'test']:
            split_dir = self.output_dir / split
            if not split_dir.exists():
                continue

            print(f"\n{split.upper()} SET:")
            total = 0

            for category_dir in sorted(split_dir.iterdir()):
                if category_dir.is_dir():
                    images = self.get_image_files(category_dir)
                    count = len(images)
                    total += count
                    print(f"  {category_dir.name}: {count} images")

            print(f"  Total: {total} images")

        print("\n" + "="*60)


def main():
    """Main function to run the dataset organizer"""
    parser = argparse.ArgumentParser(
        description='Organize dataset for oil palm fruit ripeness detection'
    )

    parser.add_argument(
        'source_dir',
        type=str,
        help='Path to source directory containing images'
    )

    parser.add_argument(
        'output_dir',
        type=str,
        help='Path to output directory for organized dataset'
    )

    parser.add_argument(
        '--train-ratio',
        type=float,
        default=0.7,
        help='Proportion of data for training (default: 0.7)'
    )

    parser.add_argument(
        '--val-ratio',
        type=float,
        default=0.15,
        help='Proportion of data for validation (default: 0.15)'
    )

    parser.add_argument(
        '--test-ratio',
        type=float,
        default=0.15,
        help='Proportion of data for testing (default: 0.15)'
    )

    parser.add_argument(
        '--seed',
        type=int,
        default=42,
        help='Random seed for reproducibility (default: 42)'
    )

    parser.add_argument(
        '--mode',
        type=str,
        choices=['category', 'flat'],
        default='category',
        help='Organization mode: "category" for images in subdirectories, "flat" for all images in one directory'
    )

    parser.add_argument(
        '--categories',
        type=str,
        nargs='+',
        help='List of category names (for flat mode)'
    )

    parser.add_argument(
        '--move',
        action='store_true',
        help='Move files instead of copying'
    )

    args = parser.parse_args()

    # Create organizer
    organizer = DatasetOrganizer(
        source_dir=args.source_dir,
        output_dir=args.output_dir,
        train_ratio=args.train_ratio,
        val_ratio=args.val_ratio,
        test_ratio=args.test_ratio,
        seed=args.seed
    )

    # Organize dataset based on mode
    if args.mode == 'category':
        organizer.organize_by_category(move=args.move)
    else:
        organizer.organize_flat(categories=args.categories, move=args.move)

    # Print summary
    organizer.print_summary()


if __name__ == '__main__':
    main()
