# Dataset Setup Guide

This guide explains how to extract and verify the Oil Palm Fruit Ripeness dataset.

## Prerequisites

- Python 3.6 or higher
- The dataset zip file (`Dataset.zip`)

## Quick Start

### Windows

```bash
python extract_dataset.py --dataset_path "C:\Users\LOW QIAO WEN\Downloads\Dataset.zip"
```

### Linux/Mac

```bash
python extract_dataset.py --dataset_path "/path/to/Dataset.zip"
```

## Script Features

The `extract_dataset.py` script will:

1. ✅ Extract the dataset zip file to a `dataset/` folder
2. ✅ Verify the expected folder structure exists
3. ✅ Count images in each ripeness category
4. ✅ Verify annotation files (train.txt, val.txt, test.txt)
5. ✅ Display a comprehensive summary report

## Expected Dataset Structure

After extraction, the dataset should have the following structure:

```
dataset/
├── immature/          # Immature fruit images
├── partiallyripe/     # Partially ripe fruit images
├── fullyripe/         # Fully ripe fruit images
├── overripe/          # Overripe fruit images
├── decayed/           # Decayed fruit images
├── train.txt          # Training set annotations
├── val.txt            # Validation set annotations
└── test.txt           # Test set annotations
```

## Command-Line Options

### Required Arguments

- `--dataset_path`: Path to the dataset zip file

### Optional Arguments

- `--output_dir`: Custom output directory name (default: `dataset`)
- `--skip_extraction`: Skip extraction and only verify existing dataset
- `--verbose`: Show detailed directory listing
- `-h, --help`: Show help message

## Usage Examples

### Basic Usage

Extract to default `dataset/` folder:
```bash
python extract_dataset.py --dataset_path "Dataset.zip"
```

### Custom Output Directory

Extract to a custom folder:
```bash
python extract_dataset.py --dataset_path "Dataset.zip" --output_dir "my_dataset"
```

### Verify Existing Dataset

Skip extraction and only verify:
```bash
python extract_dataset.py --dataset_path "Dataset.zip" --skip_extraction
```

### Verbose Mode

Show detailed file listing:
```bash
python extract_dataset.py --dataset_path "Dataset.zip" --verbose
```

## Output Example

The script provides a comprehensive report including:

```
======================================================================
 DATASET SUMMARY REPORT
======================================================================

Dataset Location: /path/to/dataset

Ripeness Categories:
Category             Image Count
-----------------------------------
immature                   1,234 ( 20.0%)
partiallyripe              1,456 ( 23.6%)
fullyripe                  1,789 ( 29.0%)
overripe                   1,012 ( 16.4%)
decayed                      678 ( 11.0%)
-----------------------------------
TOTAL IMAGES                6,169

Annotation Files:
File                      Entries
-----------------------------------
train.txt                  4,318 ( 70.0%)
val.txt                    1,234 ( 20.0%)
test.txt                     617 ( 10.0%)
-----------------------------------
TOTAL ANNOTATIONS          6,169

Dataset Size: 2.5 GB

======================================================================
```

## Troubleshooting

### "Dataset file not found" Error

- Verify the path to your zip file is correct
- Use absolute paths for clarity
- On Windows, use double backslashes `\\` or forward slashes `/`

### Permission Denied Error

- Ensure you have write permissions in the current directory
- Try running with administrator/sudo privileges if needed

### Missing Folders or Files Warning

- The script will report any missing expected folders or files
- Check the original zip file to ensure it contains all required data

## Verification Checklist

The script verifies:

- ✅ All 5 ripeness category folders exist
- ✅ Each folder contains images
- ✅ All 3 annotation files exist (train.txt, val.txt, test.txt)
- ✅ Annotation files are not empty
- ✅ Image counts per category
- ✅ Total dataset size

## Next Steps

After successful extraction and verification:

1. Review the summary report
2. Verify image counts match expectations
3. Check annotation file distributions
4. Proceed with model training

## Support

For issues or questions, please check:
- The script's help message: `python extract_dataset.py --help`
- This documentation
- The project README.md
