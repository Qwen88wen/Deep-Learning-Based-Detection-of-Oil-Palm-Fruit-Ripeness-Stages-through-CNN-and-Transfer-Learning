# 🚀 Quick Start Guide for Windows Users

This guide will help you set up the Oil Palm Fruit Ripeness Detection project on your Windows computer. No previous experience required!

---

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Step 1: Download the Project](#step-1-download-the-project)
3. [Step 2: Place Your Dataset](#step-2-place-your-dataset)
4. [Step 3: Install Python (if needed)](#step-3-install-python-if-needed)
5. [Step 4: Run the Setup Script](#step-4-run-the-setup-script)
6. [Step 5: Verify Everything Worked](#step-5-verify-everything-worked)
7. [Step 6: Next Steps](#step-6-next-steps)
8. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before you start, make sure you have:

- ✅ Windows 10 or Windows 11
- ✅ Your `Dataset.zip` file (currently at `C:\Users\LOW QIAO WEN\Downloads\Dataset.zip`)
- ✅ Internet connection (for downloading Python if needed)
- ✅ At least 2GB of free disk space

---

## Step 1: Download the Project

### Option A: Download as ZIP (Easiest)

1. **Go to the project page** on GitHub
2. **Click the green "Code" button**
   - You'll see a dropdown menu appear
3. **Click "Download ZIP"**
   - Your browser will download a file named something like `Deep-Learning-Based-Detection-of-Oil-Palm-Fruit-Ripeness-Stages-through-CNN-and-Transfer-Learning-main.zip`
4. **Extract the ZIP file**
   - Right-click on the downloaded ZIP file
   - Select "Extract All..."
   - Choose a location like `C:\Projects\` or `C:\Users\LOW QIAO WEN\Documents\`
   - Click "Extract"

**What you'll see:** A new folder with the project files will be created.

### Option B: Clone with Git (Advanced)

If you have Git installed:

1. **Open Command Prompt**
   - Press `Windows Key + R`
   - Type `cmd` and press Enter
2. **Navigate to where you want the project**
   ```cmd
   cd C:\Projects
   ```
3. **Clone the repository**
   ```cmd
   git clone https://github.com/Qwen88wen/Deep-Learning-Based-Detection-of-Oil-Palm-Fruit-Ripeness-Stages-through-CNN-and-Transfer-Learning.git
   ```

---

## Step 2: Place Your Dataset

This is a crucial step! Your dataset needs to be in the right location.

### Instructions:

1. **Locate your Dataset.zip file**
   - You mentioned it's at: `C:\Users\LOW QIAO WEN\Downloads\Dataset.zip`
2. **Copy (or move) Dataset.zip to the project folder**
   - Open File Explorer (Windows Key + E)
   - Navigate to your downloads folder
   - Find `Dataset.zip`
   - Right-click it and select "Copy" (or "Cut" if you want to move it)
3. **Paste it into the project root folder**
   - Navigate to your project folder (e.g., `C:\Projects\Deep-Learning-Based-Detection-of-Oil-Palm-Fruit-Ripeness-Stages-through-CNN-and-Transfer-Learning\`)
   - Right-click in an empty area and select "Paste"

**After this step, your folder structure should look like:**

```
Deep-Learning-Based-Detection-of-Oil-Palm-Fruit-Ripeness-Stages-through-CNN-and-Transfer-Learning/
├── Dataset.zip          ← Your dataset should be here!
├── setup_dataset.py
├── README.md
└── ... other files ...
```

**Visual check:** When you open the project folder in File Explorer, you should see `Dataset.zip` right there with the other files.

---

## Step 3: Install Python (if needed)

The setup script requires Python. Let's check if you have it and install it if needed.

### Check if Python is Already Installed

1. **Open Command Prompt**
   - Press `Windows Key + R`
   - Type `cmd` and press Enter
2. **Type this command and press Enter:**
   ```cmd
   python --version
   ```

**What you might see:**

- ✅ **If you see something like `Python 3.9.7` or `Python 3.10.5`:** Great! Python is installed. Skip to Step 4.
- ❌ **If you see `'python' is not recognized...`:** You need to install Python. Continue below.

### Install Python

1. **Download Python**
   - Go to [https://www.python.org/downloads/](https://www.python.org/downloads/)
   - Click the big yellow "Download Python 3.x.x" button
   - This will download the latest version
2. **Run the Installer**
   - Find the downloaded file (usually in Downloads folder)
   - Double-click to run it
   - **⚠️ IMPORTANT:** Check the box that says "Add Python to PATH"
     - This is at the bottom of the installer window
     - It's crucial for Python to work from Command Prompt
   - Click "Install Now"
   - Wait for installation to complete
   - Click "Close"
3. **Verify Installation**
   - Open a **NEW** Command Prompt window (close the old one)
   - Type: `python --version`
   - You should now see the Python version number

**Troubleshooting:** If `python --version` still doesn't work after installation:
- Make sure you checked "Add Python to PATH" during installation
- Try `py --version` instead
- Try restarting your computer

---

## Step 4: Run the Setup Script

Now comes the exciting part - setting up your dataset!

### Instructions:

1. **Open Command Prompt in the project folder**

   **Method 1 (Easy):**
   - Open File Explorer
   - Navigate to your project folder
   - Click in the address bar (where it shows the path)
   - Type `cmd` and press Enter
   - A Command Prompt will open in that folder

   **Method 2 (Manual):**
   - Press `Windows Key + R`
   - Type `cmd` and press Enter
   - Use the `cd` command to navigate to your project folder:
     ```cmd
     cd C:\Projects\Deep-Learning-Based-Detection-of-Oil-Palm-Fruit-Ripeness-Stages-through-CNN-and-Transfer-Learning
     ```

2. **Verify you're in the right folder**
   ```cmd
   dir
   ```
   You should see `Dataset.zip` and `setup_dataset.py` in the list.

3. **Run the setup script**
   ```cmd
   python setup_dataset.py
   ```

   **Alternative:** If `python` doesn't work, try:
   ```cmd
   py setup_dataset.py
   ```

### What to Expect

The script will run through several steps. Here's what you'll see:

```
======================================================================
  Oil Palm Fruit Ripeness Dataset Setup
======================================================================

Project directory: C:\Projects\Deep-Learning-Based-Detection-of-Oil-Palm-Fruit-Ripeness-Stages-through-CNN-and-Transfer-Learning
Looking for Dataset.zip at: C:\Projects\...\Dataset.zip

[Step 1] Checking for Dataset.zip
✓ Found Dataset.zip (XXX.XX MB)

[Step 2] Extracting Dataset.zip
   Extracting XXXX files...
✓ Dataset extracted to: C:\Projects\...\dataset_extracted

[Step 3] Analyzing dataset structure
   Directory structure:
      📁 folder1/
      📁 folder2/
      ...

   📊 Dataset Statistics:
      Total images found: XXXX
      Detected X potential classes:
         - class1: XXX images
         - class2: XXX images
         ...

✓ Dataset structure analyzed

[Step 4] Creating organized folder structure
   Creating directories:
      - C:\Projects\...\data
      - C:\Projects\...\data\train
      - C:\Projects\...\data\validation
      - C:\Projects\...\data\test

✓ Folder structure created

   ℹ️  Note: You can now organize your images into these folders:
      - Training data: C:\Projects\...\data\train
      - Validation data: C:\Projects\...\data\validation
      - Test data: C:\Projects\...\data\test

======================================================================
  Setup Complete!
======================================================================

✓ Dataset setup completed successfully!

📋 Next Steps:
   1. Review the extracted dataset in: dataset_extracted/
   2. Organize images into train/validation/test folders if needed
   3. Run your training script to start model training

======================================================================
```

**Time estimate:** Depending on your dataset size, this might take 1-5 minutes.

---

## Step 5: Verify Everything Worked

Let's make sure the setup was successful!

### Verification Checklist

1. **Check for the extracted folder**
   - Open File Explorer
   - Navigate to your project folder
   - You should see a new folder called `dataset_extracted`
   - Open it and verify you can see your image files

2. **Check for the organized data folder**
   - In your project folder, you should see a new folder called `data`
   - Inside `data`, you should see three folders:
     - `train`
     - `validation`
     - `test`

3. **Check the Command Prompt output**
   - Did you see "Setup Complete!" message?
   - Did it show the number of images found?
   - Were there any error messages? (If yes, see [Troubleshooting](#troubleshooting))

**Your folder structure should now look like:**

```
Deep-Learning-Based-Detection-of-Oil-Palm-Fruit-Ripeness-Stages-through-CNN-and-Transfer-Learning/
├── Dataset.zip                    ← Original dataset
├── dataset_extracted/             ← Extracted files
│   └── ... (your image files and folders)
├── data/                          ← Organized structure
│   ├── train/
│   ├── validation/
│   └── test/
├── setup_dataset.py
└── README.md
```

### Visual Confirmation

**What success looks like:**
- ✅ No error messages in Command Prompt
- ✅ `dataset_extracted` folder exists and contains images
- ✅ `data` folder exists with train/validation/test subfolders
- ✅ You can see all your images in the `dataset_extracted` folder

---

## Step 6: Next Steps

Congratulations! Your dataset is now set up. Here's what you can do next:

### Immediate Next Steps

1. **Explore Your Dataset**
   - Browse the `dataset_extracted` folder
   - Look at the images
   - Understand the folder structure
   - Note the different ripeness stages

2. **Organize Your Data (If Needed)**
   - If your dataset isn't already split, you'll need to organize images into:
     - `data/train/` - Images for training the model (typically 70-80% of data)
     - `data/validation/` - Images for validating during training (typically 10-15%)
     - `data/test/` - Images for final testing (typically 10-15%)
   - Within each folder, create subfolders for each ripeness stage/class

3. **Install Deep Learning Libraries**
   - You'll need TensorFlow or PyTorch for training
   - Open Command Prompt in your project folder and run:
     ```cmd
     pip install tensorflow
     # OR
     pip install torch torchvision
     ```
   - For a complete setup, you might also want:
     ```cmd
     pip install numpy pandas matplotlib scikit-learn pillow
     ```

### Learning Resources

If you're new to deep learning, here are some helpful resources:

- **TensorFlow Tutorial:** [https://www.tensorflow.org/tutorials](https://www.tensorflow.org/tutorials)
- **PyTorch Tutorial:** [https://pytorch.org/tutorials/](https://pytorch.org/tutorials/)
- **Image Classification Guide:** Search for "CNN image classification tutorial"

### Ready to Train?

Once you've organized your data and installed the necessary libraries, you can:

1. Create a training script (or use an existing one)
2. Define your CNN or transfer learning model
3. Train on your oil palm fruit images
4. Evaluate the results
5. Make predictions on new images!

---

## Troubleshooting

### Problem: "Dataset.zip not found"

**Error message:**
```
✗ ERROR: Dataset.zip not found at: C:\...\Dataset.zip
```

**Solutions:**
1. Make sure you copied `Dataset.zip` to the project root folder
2. Check the file name - it must be exactly `Dataset.zip` (case-sensitive)
3. Verify you're running the script from the correct folder
4. Use `dir` command to list files and confirm `Dataset.zip` is there

---

### Problem: "Python is not recognized"

**Error message:**
```
'python' is not recognized as an internal or external command
```

**Solutions:**
1. Try using `py` instead of `python`
2. Make sure you installed Python with "Add to PATH" option checked
3. Restart Command Prompt after installing Python
4. Restart your computer if needed
5. Reinstall Python with "Add to PATH" checked

---

### Problem: "Access Denied" or "Permission Error"

**Error message:**
```
PermissionError: [Errno 13] Permission denied
```

**Solutions:**
1. Close any programs that might be using the dataset files
2. Run Command Prompt as Administrator:
   - Search for "cmd" in Start menu
   - Right-click "Command Prompt"
   - Select "Run as administrator"
   - Navigate to your project folder and run the script again
3. Make sure the dataset files aren't opened in another program (like an image viewer)
4. Check that you have write permissions to the project folder

---

### Problem: "Dataset.zip is corrupted"

**Error message:**
```
✗ ERROR: Dataset.zip is corrupted or not a valid zip file
```

**Solutions:**
1. Re-download the Dataset.zip file
2. Make sure the download completed fully (check file size)
3. Try extracting it manually with WinRAR or 7-Zip to verify it's not corrupted
4. Download from a different source if available

---

### Problem: "Not enough disk space"

**Error message:**
```
OSError: [Errno 28] No space left on device
```

**Solutions:**
1. Check how much free space you have:
   - Open File Explorer
   - Right-click on your drive (C:)
   - Select "Properties"
2. You need at least 2x the size of Dataset.zip in free space
3. Delete unnecessary files or move the project to a drive with more space
4. Empty your Recycle Bin

---

### Problem: Script runs but no images found

**Output shows:**
```
Total images found: 0
```

**Solutions:**
1. Open the `dataset_extracted` folder and manually check if images are there
2. The images might be in a nested folder - look inside subdirectories
3. Check if images have supported extensions (.jpg, .jpeg, .png, .bmp, .gif)
4. The folder structure in your ZIP might be different than expected

---

### Problem: Script freezes or takes too long

**Symptoms:**
- Script appears to be stuck
- No output for several minutes

**Solutions:**
1. Be patient! Large datasets take time to extract (5-10 minutes for very large files)
2. Check Task Manager to see if Python is still working:
   - Press `Ctrl + Shift + Esc`
   - Look for "python.exe" in the process list
   - Check if CPU or Disk is being used
3. If truly frozen (no activity for 15+ minutes), press `Ctrl + C` to cancel
4. Try extracting Dataset.zip manually first, then run the script again

---

### Still Having Issues?

If you're still experiencing problems:

1. **Check the error message carefully** - It often tells you exactly what's wrong
2. **Take a screenshot** of the error and the command you ran
3. **Search for the error message** online - someone else has likely encountered it
4. **Ask for help:**
   - Create an issue on the project's GitHub page
   - Include:
     - Your Windows version
     - Python version (`python --version`)
     - The exact command you ran
     - The complete error message
     - Screenshots if possible

---

## 💡 Tips for Success

- **Use the right folder:** Always make sure you're in the project folder when running commands
- **Read error messages:** They usually tell you exactly what went wrong
- **One step at a time:** Don't rush through the steps
- **Keep backups:** Keep a copy of your original Dataset.zip file
- **Close unnecessary programs:** This prevents file access conflicts
- **Check file names:** Make sure Dataset.zip is spelled exactly right

---

## 🎉 Success!

If you've made it through this guide successfully, you now have:

- ✅ The project downloaded and set up
- ✅ Your dataset extracted and organized
- ✅ A proper folder structure for training
- ✅ Knowledge of what to do next

**Congratulations!** You're ready to start working with deep learning for oil palm fruit ripeness detection!

---

## 📚 Additional Resources

### Windows Command Prompt Basics

- `cd <folder>` - Change directory
- `dir` - List files in current directory
- `cd ..` - Go up one folder
- `cls` - Clear the screen
- `exit` - Close Command Prompt

### Useful Commands for This Project

```cmd
# Check Python version
python --version

# Install a package
pip install package-name

# List installed packages
pip list

# Run the setup script
python setup_dataset.py

# Navigate to project folder (example)
cd C:\Projects\Deep-Learning-Based-Detection-of-Oil-Palm-Fruit-Ripeness-Stages-through-CNN-and-Transfer-Learning
```

---

**Last Updated:** November 2025

**Questions or feedback?** Feel free to open an issue on the GitHub repository!

---

**Happy Coding! 🌴🔬🤖**
