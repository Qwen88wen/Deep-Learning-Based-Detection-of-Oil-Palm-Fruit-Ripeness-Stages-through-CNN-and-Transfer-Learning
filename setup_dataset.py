"""
Dataset Setup Script for Oil Palm Fruit Ripeness Detection
This script extracts and organizes the Dataset.zip file for training and testing.
"""

import os
import zipfile
import shutil
from pathlib import Path


def print_header(message):
    """Print a formatted header message."""
    print("\n" + "=" * 70)
    print(f"  {message}")
    print("=" * 70)


def print_step(step_num, message):
    """Print a formatted step message."""
    print(f"\n[Step {step_num}] {message}")


def print_success(message):
    """Print a success message."""
    print(f"✓ {message}")


def print_error(message):
    """Print an error message."""
    print(f"✗ ERROR: {message}")


def check_dataset_zip(dataset_path):
    """Check if Dataset.zip exists."""
    print_step(1, "Checking for Dataset.zip")

    if not os.path.exists(dataset_path):
        print_error(f"Dataset.zip not found at: {dataset_path}")
        print("\nPlease make sure Dataset.zip is placed in the project root directory.")
        print("Expected location: <project_folder>/Dataset.zip")
        return False

    file_size = os.path.getsize(dataset_path) / (1024 * 1024)  # Convert to MB
    print_success(f"Found Dataset.zip ({file_size:.2f} MB)")
    return True


def extract_dataset(dataset_path, extract_to):
    """Extract the Dataset.zip file."""
    print_step(2, "Extracting Dataset.zip")

    try:
        with zipfile.ZipFile(dataset_path, 'r') as zip_ref:
            # Get total number of files
            file_count = len(zip_ref.namelist())
            print(f"   Extracting {file_count} files...")

            # Extract all files
            zip_ref.extractall(extract_to)

        print_success(f"Dataset extracted to: {extract_to}")
        return True
    except zipfile.BadZipFile:
        print_error("Dataset.zip is corrupted or not a valid zip file")
        return False
    except Exception as e:
        print_error(f"Failed to extract dataset: {str(e)}")
        return False


def analyze_dataset_structure(extract_path):
    """Analyze and display the dataset structure."""
    print_step(3, "Analyzing dataset structure")

    # Find all directories in the extracted folder
    dataset_path = Path(extract_path)

    # Look for common dataset folder names
    possible_dataset_folders = list(dataset_path.glob("**/"))

    print("\n   Directory structure:")
    for folder in sorted(possible_dataset_folders[:20]):  # Show first 20 folders
        relative_path = folder.relative_to(extract_path)
        if relative_path != Path('.'):
            depth = len(relative_path.parts)
            indent = "   " * depth
            print(f"   {indent}📁 {relative_path.name}/")

    # Count image files
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif']
    image_count = 0
    class_folders = {}

    for ext in image_extensions:
        for img_file in dataset_path.glob(f"**/*{ext}"):
            image_count += 1
            # Try to identify class from parent folder
            parent = img_file.parent.name
            if parent not in class_folders:
                class_folders[parent] = 0
            class_folders[parent] += 1

    print(f"\n   📊 Dataset Statistics:")
    print(f"      Total images found: {image_count}")

    if class_folders:
        print(f"      Detected {len(class_folders)} potential classes:")
        for class_name, count in sorted(class_folders.items()):
            print(f"         - {class_name}: {count} images")

    print_success("Dataset structure analyzed")
    return True


def create_organized_structure(extract_path):
    """Create organized folder structure for training."""
    print_step(4, "Creating organized folder structure")

    # Create main directories
    data_dir = Path(extract_path).parent / "data"
    train_dir = data_dir / "train"
    val_dir = data_dir / "validation"
    test_dir = data_dir / "test"

    print(f"   Creating directories:")
    print(f"      - {data_dir}")
    print(f"      - {train_dir}")
    print(f"      - {val_dir}")
    print(f"      - {test_dir}")

    # Create directories
    for directory in [train_dir, val_dir, test_dir]:
        directory.mkdir(parents=True, exist_ok=True)

    print_success("Folder structure created")
    print("\n   ℹ️  Note: You can now organize your images into these folders:")
    print(f"      - Training data: {train_dir}")
    print(f"      - Validation data: {val_dir}")
    print(f"      - Test data: {test_dir}")

    return True


def main():
    """Main setup function."""
    print_header("Oil Palm Fruit Ripeness Dataset Setup")

    # Get the project root directory
    project_root = Path(__file__).parent
    dataset_zip = project_root / "Dataset.zip"
    extract_path = project_root / "dataset_extracted"

    print(f"\nProject directory: {project_root}")
    print(f"Looking for Dataset.zip at: {dataset_zip}")

    # Step 1: Check if Dataset.zip exists
    if not check_dataset_zip(dataset_zip):
        return

    # Step 2: Extract dataset
    if extract_path.exists():
        print(f"\n   ⚠️  Warning: {extract_path} already exists")
        response = input("   Do you want to re-extract? (y/n): ").lower()
        if response == 'y':
            print("   Removing old extraction...")
            shutil.rmtree(extract_path)
        else:
            print("   Skipping extraction...")
            extract_success = True
    else:
        extract_success = extract_dataset(dataset_zip, extract_path)

    if not extract_success:
        return

    # Step 3: Analyze structure
    analyze_dataset_structure(extract_path)

    # Step 4: Create organized structure
    create_organized_structure(extract_path)

    # Final message
    print_header("Setup Complete!")
    print("\n✓ Dataset setup completed successfully!")
    print("\n📋 Next Steps:")
    print("   1. Review the extracted dataset in: dataset_extracted/")
    print("   2. Organize images into train/validation/test folders if needed")
    print("   3. Run your training script to start model training")
    print("\n" + "=" * 70 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup cancelled by user")
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        import traceback
        traceback.print_exc()
