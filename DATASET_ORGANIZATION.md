# Dataset Organization Guide

This guide explains how to organize the Oil Palm Fruit Ripeness dataset for deep learning training.

## Overview

The `organize_dataset.py` script transforms the raw dataset structure into a clean, organized format suitable for PyTorch, TensorFlow, and other deep learning frameworks.

## Dataset Structure

### Raw Dataset (Input)
```
dataset/Dataset/
├── Images/
│   ├── 0Immature/      (759 images)
│   ├── 1PartiallyRipe/ (1405 images)
│   ├── 2FullyRipe/     (1489 images)
│   ├── 3OverRipe/      (665 images)
│   └── 4Decayed/       (411 images)
└── Train_val_test_split/
    ├── Training.txt
    ├── Validation.txt
    └── Testing.txt
```

### Organized Dataset (Output)
```
organized_dataset/
├── train/
│   ├── immature/
│   ├── partiallyripe/
│   ├── fullyripe/
│   ├── overripe/
│   └── decayed/
├── val/
│   ├── immature/
│   ├── partiallyripe/
│   ├── fullyripe/
│   ├── overripe/
│   └── decayed/
├── test/
│   ├── immature/
│   ├── partiallyripe/
│   ├── fullyripe/
│   ├── overripe/
│   └── decayed/
└── dataset_info.json
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Install Dependencies
```bash
pip install -r requirements_organize.txt
```

Or install manually:
```bash
pip install tqdm
```

## Usage

### Basic Usage
```bash
python organize_dataset.py --source dataset/Dataset --output organized_dataset
```

### With Verbose Logging
```bash
python organize_dataset.py --source dataset/Dataset --output organized_dataset --verbose
```

### Skip Verification
```bash
python organize_dataset.py --source dataset/Dataset --output organized_dataset --no-verify
```

## Command-Line Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--source` | Yes | Source directory containing Images/ and Train_val_test_split/ |
| `--output` | Yes | Output directory for organized dataset |
| `--verbose` | No | Enable verbose logging for debugging |
| `--no-verify` | No | Skip verification step after organization |

## Features

### 1. Intelligent File Mapping
- Automatically maps filenames to source folders based on prefixes
- Handles all 5 ripeness classes: Immature, PartiallyRipe, FullyRipe, OverRipe, Decayed

### 2. Progress Tracking
- Real-time progress bars for each split (train/val/test)
- Clear visual feedback during copying

### 3. Comprehensive Statistics
The script generates detailed statistics including:
- Total images per split
- Per-class distribution in each split
- Overall class distribution with percentages
- Balance analysis with imbalance ratios

### 4. Metadata Generation
Creates `dataset_info.json` with:
- Dataset version and description
- Complete statistics
- Directory structure information
- Timestamp of organization

### 5. Verification
- Automatically verifies directory creation
- Validates image counts
- Reports any issues found

### 6. Cross-Platform Support
- Uses `pathlib` for Windows/Linux/Mac compatibility
- Proper path handling for all operating systems
- Preserves file metadata (timestamps, permissions)

## Output Files

### dataset_info.json
Contains complete metadata about the organized dataset:

```json
{
  "dataset_name": "Oil Palm Fruit Ripeness Dataset",
  "version": "1.0",
  "classes": ["immature", "partiallyripe", "fullyripe", "overripe", "decayed"],
  "num_classes": 5,
  "statistics": {
    "total_images": 4729,
    "splits": {
      "train": { "total": ..., "classes": {...} },
      "val": { "total": ..., "classes": {...} },
      "test": { "total": ..., "classes": {...} }
    },
    "class_distribution": {...},
    "balance_analysis": {...}
  }
}
```

## Class Mapping

| Original Folder | Class Name | Filename Prefix |
|----------------|------------|-----------------|
| 0Immature | immature | Immature*.jpg |
| 1PartiallyRipe | partiallyripe | PartiallyRipe*.jpg |
| 2FullyRipe | fullyripe | FullyRipe*.jpg |
| 3OverRipe | overripe | OverRipe*.jpg |
| 4Decayed | decayed | Decayed*.jpg |

## Expected Output

When you run the script, you'll see:

1. **Directory Creation**: Confirmation of directory structure creation
2. **Progress Bars**: Real-time copying progress for each split
3. **Summary Report**: Detailed statistics and balance analysis
4. **Verification**: Confirmation that organization completed successfully

### Example Output
```
2025-11-19 10:00:00 - INFO - Source directory: /path/to/dataset/Dataset
2025-11-19 10:00:00 - INFO - Output directory: /path/to/organized_dataset

📁 Creating directory structure...
2025-11-19 10:00:01 - INFO - Created directory structure at: /path/to/organized_dataset

📋 Copying images...
Copying train: 100%|████████████████████| 3381/3381 [00:15<00:00, 220.67img/s]
Copying val: 100%|██████████████████████| 673/673 [00:03<00:00, 195.43img/s]
Copying test: 100%|█████████████████████| 675/675 [00:03<00:00, 201.22img/s]

======================================================================
                  DATASET ORGANIZATION SUMMARY
======================================================================

Total Images: 4729

📊 Split Distribution:
...
```

## Troubleshooting

### Issue: "Source directory does not exist"
**Solution**: Verify the path to your dataset and use the correct relative or absolute path.

### Issue: "Split file not found"
**Solution**: Ensure Training.txt, Validation.txt, and Testing.txt exist in Train_val_test_split/ folder.

### Issue: "Source not found" errors
**Solution**: Some images listed in the split files might be missing. The script will skip these and report them.

### Issue: Import error for tqdm
**Solution**: Install dependencies: `pip install -r requirements_organize.txt`

## Using the Organized Dataset

### PyTorch Example
```python
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                        std=[0.229, 0.224, 0.225])
])

train_dataset = datasets.ImageFolder('organized_dataset/train', transform=transform)
val_dataset = datasets.ImageFolder('organized_dataset/val', transform=transform)
test_dataset = datasets.ImageFolder('organized_dataset/test', transform=transform)

train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
val_loader = DataLoader(val_dataset, batch_size=32, shuffle=False)
test_loader = DataLoader(test_dataset, batch_size=32, shuffle=False)
```

### TensorFlow/Keras Example
```python
from tensorflow.keras.preprocessing.image import ImageDataGenerator

datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    horizontal_flip=True
)

train_generator = datagen.flow_from_directory(
    'organized_dataset/train',
    target_size=(224, 224),
    batch_size=32,
    class_mode='categorical'
)

val_generator = datagen.flow_from_directory(
    'organized_dataset/val',
    target_size=(224, 224),
    batch_size=32,
    class_mode='categorical'
)
```

## Best Practices

1. **Backup**: Always keep a backup of your original dataset
2. **Verification**: Run with verification enabled (default) to catch issues
3. **Storage**: Ensure you have sufficient disk space (dataset will be copied, not moved)
4. **Review**: Check the statistics output to ensure the split is as expected

## Notes

- The script **copies** files rather than moving them to preserve the original dataset
- File metadata (timestamps, permissions) is preserved during copying
- Progress bars provide real-time feedback for large datasets
- The script handles missing files gracefully and reports them
- All paths are cross-platform compatible (Windows/Linux/Mac)

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Run with `--verbose` flag for detailed logging
3. Review the generated `dataset_info.json` for insights
4. Check the console output for specific error messages

## License

This script is part of the Oil Palm Fruit Ripeness Detection project.
