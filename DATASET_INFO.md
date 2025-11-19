# Dataset Information

## An Ordinal Dataset for Ripeness Level Classification in Oil Palm Fruit Quality Grading

This document provides detailed information about the dataset used in this project.

### Dataset Overview

- **Dataset Name:** An Ordinal Dataset for Ripeness Level Classification in Oil Palm Fruit Quality Grading
- **Source:** Mendeley Data
- **Format:** Image dataset with text annotation files
- **License:** [To be added - check Mendeley Data page]
- **DOI:** [To be added - see CITATION.cff]
- **URL:** [To be added - see CITATION.cff]

### Dataset Description

This dataset contains images of oil palm fruits at various stages of ripeness, specifically designed for quality grading and classification tasks. The dataset addresses the critical need for automated quality control in palm oil production, where accurate ripeness assessment directly impacts oil quality and yield.

### Classification Categories

The dataset includes **5 ordinal ripeness classes**, arranged from least to most mature:

#### 1. Immature
- **Description:** Unripe fruits not ready for harvest
- **Characteristics:**
  - Green or dark purple coloration
  - Hard texture
  - Low oil content
  - Not suitable for oil extraction
- **Importance:** Identifying immature fruits prevents premature harvesting and quality degradation

#### 2. Partially Ripe
- **Description:** Fruits in early stages of ripening
- **Characteristics:**
  - Mixed coloration (green with some orange/red)
  - Transitional stage
  - Oil content beginning to develop
  - Not yet optimal for harvest
- **Importance:** Indicates fruits approaching optimal harvest time

#### 3. Fully Ripe
- **Description:** Optimal ripeness for harvest
- **Characteristics:**
  - Bright orange to red coloration
  - Optimal oil content and quality
  - Ideal texture and firmness
  - Peak commercial value
- **Importance:** This is the target category for harvesting - maximum oil yield and quality

#### 4. Overripe
- **Description:** Past optimal harvest time
- **Characteristics:**
  - Dark red to brownish coloration
  - Beginning to soften
  - Oil quality may start degrading
  - Risk of fruit drop
- **Importance:** Should be harvested immediately to minimize quality loss

#### 5. Decayed
- **Description:** Spoiled or damaged fruits
- **Characteristics:**
  - Dark brown or black coloration
  - Visible decay or damage
  - Significantly degraded oil quality
  - May have fallen from bunch
- **Importance:** Should be removed from production to maintain quality standards

### Dataset Structure

```
dataset/
├── immature/           # Class 1: Immature fruits
│   ├── image_001.jpg
│   ├── image_002.jpg
│   └── ...
├── partiallyripe/      # Class 2: Partially ripe fruits
│   ├── image_001.jpg
│   ├── image_002.jpg
│   └── ...
├── fullyripe/          # Class 3: Fully ripe fruits (optimal)
│   ├── image_001.jpg
│   ├── image_002.jpg
│   └── ...
├── overripe/           # Class 4: Overripe fruits
│   ├── image_001.jpg
│   ├── image_002.jpg
│   └── ...
├── decayed/            # Class 5: Decayed fruits
│   ├── image_001.jpg
│   ├── image_002.jpg
│   └── ...
├── train.txt           # Training set annotations
├── val.txt             # Validation set annotations
├── test.txt            # Test set annotations
└── dataset_summary.json # Generated statistics file
```

### Annotation Files

The dataset includes three annotation files that define the train/validation/test splits:

#### train.txt
- Contains image paths and labels for training set
- Format: `<relative_path> <class_label>`
- Example: `immature/image_001.jpg 0`

#### val.txt
- Contains image paths and labels for validation set
- Used for hyperparameter tuning and model selection
- Same format as train.txt

#### test.txt
- Contains image paths and labels for test set
- Used for final model evaluation
- Same format as train.txt

### Class Label Encoding

| Class Name      | Numeric Label | Ordinal Order |
|----------------|---------------|---------------|
| immature       | 0             | 1st (least ripe) |
| partiallyripe  | 1             | 2nd           |
| fullyripe      | 2             | 3rd (optimal) |
| overripe       | 3             | 4th           |
| decayed        | 4             | 5th (most degraded) |

### Dataset Statistics

After running the setup script (`python src/setup_local_dataset.py`), detailed statistics will be generated in `dataset_summary.json`, including:

- Total number of images
- Images per class
- Class distribution percentages
- Dataset split information
- Generation timestamp

### Image Specifications

- **Format:** JPG/JPEG (typical)
- **Color Space:** RGB
- **Resolution:** Variable (to be verified during setup)
- **Content:** Individual oil palm fruits or fruit bunches

### Data Collection Context

The dataset was designed for ordinal classification tasks, where the order of ripeness stages is meaningful. This ordinal nature is important because:

1. **Sequential progression:** Fruits naturally progress through these stages
2. **Misclassification cost:** Confusing adjacent classes (e.g., partially ripe vs. fully ripe) is less critical than distant classes (e.g., immature vs. overripe)
3. **Quality grading:** The ordinal structure reflects real-world quality assessment

### Recommended Usage

#### For Training Deep Learning Models

1. **Data Preprocessing:**
   - Resize images to consistent dimensions (e.g., 224x224 for transfer learning)
   - Normalize pixel values (0-1 or mean/std normalization)
   - Consider aspect ratio preservation

2. **Data Augmentation:**
   - Random rotations (±15-30 degrees)
   - Random flips (horizontal/vertical)
   - Brightness and contrast adjustments
   - Random crops and scaling
   - Color jittering

3. **Class Imbalance Handling:**
   - Check class distribution in dataset_summary.json
   - Apply class weights if needed
   - Use stratified sampling
   - Consider oversampling minority classes or undersampling majority classes

4. **Loss Functions:**
   - Standard: Categorical cross-entropy
   - For ordinal data: Ordinal loss functions (e.g., ordinal regression)
   - Custom: Weighted cross-entropy based on ordinal distance

#### For Transfer Learning

Recommended pre-trained models:

- **ResNet-50/101:** Strong performance on agricultural datasets
- **EfficientNet-B0 to B7:** Excellent accuracy-efficiency trade-off
- **VGG-16/19:** Simpler architecture, good baseline
- **MobileNet-V2/V3:** For mobile deployment
- **Inception-V3:** Good feature extraction capabilities
- **DenseNet:** Efficient feature reuse

#### Evaluation Metrics

1. **Standard Metrics:**
   - Accuracy
   - Precision, Recall, F1-Score (per class)
   - Confusion matrix

2. **Ordinal Metrics:**
   - Mean Absolute Error (MAE) on ordinal labels
   - Adjacent accuracy (correct or off-by-one)
   - Kendall's Tau or Spearman's correlation

3. **Business Metrics:**
   - Fully ripe detection rate (critical for harvest timing)
   - False positive rate for immature (avoid premature harvest)
   - Decayed detection rate (quality control)

### Citation

When using this dataset, please cite:

1. **The dataset itself:**
   ```
   [Author names]. (Year). An Ordinal Dataset for Ripeness Level Classification
   in Oil Palm Fruit Quality Grading. Mendeley Data.
   DOI: [To be added]
   URL: [To be added]
   ```

2. **This project (if applicable):**
   See CITATION.cff for BibTeX format

### Related Research

This dataset can be used for various research purposes:

- **Classification:** Multi-class ripeness classification
- **Ordinal Regression:** Leveraging the ordinal nature of ripeness stages
- **Quality Assessment:** Automated quality grading systems
- **Harvest Optimization:** Determining optimal harvest timing
- **Transfer Learning:** Pre-training for other fruit ripeness tasks
- **Domain Adaptation:** Adapting to different oil palm varieties or growing conditions

### Data Quality Considerations

When working with this dataset:

1. **Inspect samples:** Review images from each class to understand visual characteristics
2. **Check for outliers:** Identify potentially mislabeled or poor-quality images
3. **Validate splits:** Ensure train/val/test splits are properly stratified
4. **Consider environmental factors:** Lighting conditions, image capture setup, fruit variety
5. **Document preprocessing:** Keep track of all preprocessing steps for reproducibility

### Limitations and Challenges

Potential limitations to be aware of:

- **Class boundaries:** Ripeness stages form a continuum; boundaries may be subjective
- **Imaging conditions:** Variations in lighting, angle, background
- **Fruit variety:** May be specific to certain oil palm varieties
- **Seasonal variations:** Ripeness characteristics might vary by season
- **Scale variation:** Fruits at different distances from camera
- **Occlusion:** Fruits partially hidden in bunches

### Best Practices

1. **Always use the provided splits:** Don't create custom splits unless necessary
2. **Report comprehensive metrics:** Include both standard and ordinal metrics
3. **Visualize predictions:** Use confusion matrices to understand error patterns
4. **Consider ordinal structure:** Adjacent class errors are less severe
5. **Test on edge cases:** Pay attention to boundary cases between classes
6. **Document thoroughly:** Record all experimental settings and hyperparameters

### Support and Questions

For questions about the dataset:

1. **Dataset-specific questions:** Refer to the original Mendeley Data page
2. **Setup issues:** Check the setup script output and dataset_summary.json
3. **Project questions:** Open an issue on the GitHub repository

### Updates and Versioning

- **Dataset Version:** Check Mendeley Data for version information
- **Setup Script Version:** See git commit history
- **Last Updated:** Check dataset_summary.json generation timestamp

---

## Quick Reference

| Item | Value |
|------|-------|
| Number of Classes | 5 (ordinal) |
| Class Names | immature, partiallyripe, fullyripe, overripe, decayed |
| Optimal Class | fullyripe (class 2) |
| Image Format | JPG/JPEG |
| Splits Provided | Yes (train/val/test) |
| Annotation Format | Text files with paths and labels |
| Application Domain | Agriculture, Quality Control, Computer Vision |

---

**Last Updated:** [Generated by setup script]
**For Setup:** Run `python src/setup_local_dataset.py`
**For Statistics:** Check `dataset/dataset_summary.json` after setup
