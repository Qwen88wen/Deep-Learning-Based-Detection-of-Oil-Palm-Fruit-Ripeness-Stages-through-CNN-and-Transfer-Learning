# Deep Learning Based Detection of Oil Palm Fruit Ripeness Stages

A deep learning-based system for detecting and classifying oil palm fruit ripeness stages using Convolutional Neural Networks (CNN) and Transfer Learning techniques.

## Overview

This project implements a computer vision system to automatically classify oil palm fruits into five distinct ripeness categories:

- **Immature** - Unripe fruits not ready for harvest
- **Partially Ripe** - Fruits beginning to ripen
- **Fully Ripe** - Optimal ripeness for harvest
- **Overripe** - Past optimal harvest time
- **Decayed** - Spoiled or damaged fruits

Accurate ripeness detection is crucial for:
- Optimizing harvest timing
- Improving oil quality and yield
- Reducing manual inspection labor
- Enhancing quality control in palm oil production

## Dataset

This project uses the **"An Ordinal Dataset for Ripeness Level Classification in Oil Palm Fruit Quality Grading"** dataset from Mendeley Data.

### Dataset Information

- **Total Classes:** 5 (immature, partiallyripe, fullyripe, overripe, decayed)
- **Format:** Image dataset with annotation files
- **Splits:** Pre-defined train/validation/test splits
- **Source:** Mendeley Data

For detailed dataset information, see [DATASET_INFO.md](DATASET_INFO.md)

### Dataset Citation

Please cite the dataset if you use it in your research:

```
[Citation information to be added - see CITATION.cff]
```

## Project Structure

```
.
├── dataset/                    # Dataset directory (created by setup script)
│   ├── immature/              # Immature fruit images
│   ├── partiallyripe/         # Partially ripe fruit images
│   ├── fullyripe/             # Fully ripe fruit images
│   ├── overripe/              # Overripe fruit images
│   ├── decayed/               # Decayed fruit images
│   ├── train.txt              # Training set annotations
│   ├── val.txt                # Validation set annotations
│   ├── test.txt               # Test set annotations
│   └── dataset_summary.json   # Dataset statistics
├── src/                       # Source code
│   └── setup_local_dataset.py # Dataset setup script
├── models/                    # Trained models (to be created)
├── notebooks/                 # Jupyter notebooks (to be created)
├── CITATION.cff              # Citation information
├── DATASET_INFO.md           # Detailed dataset documentation
└── README.md                 # This file
```

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager
- 272 MB free disk space for dataset
- Additional space for model training

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/your-repo.git
   cd your-repo
   ```

2. **Download the dataset**

   Download the dataset from Mendeley Data:
   - Dataset: "An Ordinal Dataset for Ripeness Level Classification in Oil Palm Fruit Quality Grading"
   - Place the downloaded `Dataset.zip` file in the project root directory

3. **Set up the dataset**
   ```bash
   python src/setup_local_dataset.py
   ```

   This script will:
   - Extract Dataset.zip to the `dataset/` folder
   - Verify all 5 class folders exist
   - Verify annotation files (train.txt, val.txt, test.txt)
   - Count images in each class
   - Generate `dataset_summary.json` with statistics
   - Display a complete summary report

### Dataset Setup Output

The setup script provides clear, color-coded output showing:

```
✓ Found Dataset.zip (272.00 MB)
✓ Successfully extracted files
✓ Found class folder: immature
✓ Found class folder: partiallyripe
✓ Found class folder: fullyripe
✓ Found class folder: overripe
✓ Found class folder: decayed
✓ All 5 class folders verified!

Image counts by class:
  immature       :   XXX images
  partiallyripe  :   XXX images
  fullyripe      :   XXX images
  overripe       :   XXX images
  decayed        :   XXX images

✓ Total images: XXXX
```

## Usage

### 1. Verify Dataset Setup

After running the setup script, check the generated `dataset_summary.json`:

```bash
cat dataset/dataset_summary.json
```

### 2. Training Models (Coming Soon)

Training scripts will be added for:
- Custom CNN architectures
- Transfer learning with pre-trained models (ResNet, VGG, EfficientNet, etc.)
- Model evaluation and comparison

### 3. Making Predictions (Coming Soon)

Inference scripts for classifying new oil palm fruit images

## Features

- Beginner-friendly setup process with clear instructions
- Automated dataset verification and statistics generation
- Support for multiple deep learning architectures
- Pre-defined train/validation/test splits
- Comprehensive documentation

## Development Roadmap

- [x] Dataset setup and verification script
- [x] Project documentation
- [ ] Data preprocessing and augmentation
- [ ] Custom CNN model implementation
- [ ] Transfer learning implementations
- [ ] Model training scripts
- [ ] Model evaluation and comparison
- [ ] Inference and prediction scripts
- [ ] Web application for deployment
- [ ] Mobile app integration

## Requirements

Core dependencies (to be installed):

```
tensorflow>=2.10.0
keras>=2.10.0
numpy>=1.21.0
matplotlib>=3.5.0
scikit-learn>=1.0.0
Pillow>=9.0.0
pandas>=1.4.0
```

A `requirements.txt` file will be provided for easy installation.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Dataset providers on Mendeley Data
- The deep learning and computer vision community
- Contributors to TensorFlow, Keras, and PyTorch frameworks

## Contact

For questions or feedback, please open an issue on GitHub.

## Citation

If you use this code in your research, please cite:

```bibtex
@software{oil_palm_ripeness_detection,
  title = {Deep Learning Based Detection of Oil Palm Fruit Ripeness Stages through CNN and Transfer Learning},
  author = {Your Name},
  year = {2025},
  url = {https://github.com/yourusername/your-repo}
}
```

Also remember to cite the dataset (see CITATION.cff for details).

---

**Note:** This is an active research project. More features and improvements will be added regularly.

🌴 Happy Palm Oil Research! 🌴