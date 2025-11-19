# Dataset Setup Guide

## Problem: Google Drive Access Denied

Despite setting permissions to "Anyone with the link", programmatic downloads are still failing with "Access denied".

## Solution Options

### Option 1: Fix Google Drive Permissions (Recommended)

1. **Go to Google Drive** and locate the Dataset.zip file
2. **Right-click** on Dataset.zip → Select "Share"
3. Under "General access", click "Change"
4. Select **"Anyone with the link"**
5. **IMPORTANT**: Make sure the dropdown next to it says **"Viewer"** (not "Restricted")
6. Click "Done"

**Additional step that often helps:**
7. Click "Copy link" to get the sharing URL
8. Open an **incognito/private browser window**
9. Paste the link and try to download manually
10. If you can download in incognito mode, programmatic access should work

### Option 2: Use Alternative Download Methods

#### A. Upload to a Different Service

Consider uploading to one of these services that work better with programmatic downloads:
- **Dropbox**: Create a public share link
- **OneDrive**: Create a public share link
- **Mega.nz**: Free large file hosting
- **GitHub Releases**: If file is under 2GB (can split if needed)

#### B. Direct HTTP Server

If you have hosting available:
```bash
# Upload to a simple HTTP server
scp Dataset.zip user@yourserver.com:/var/www/html/
# Then download with:
wget http://yourserver.com/Dataset.zip
```

### Option 3: Manual Download Instructions

If automated download continues to fail, here's the manual process:

1. Download Dataset.zip manually from Google Drive
2. Place it in this repository directory
3. Run the extraction script:

```bash
python3 -c "
import zipfile
import os

print('Extracting Dataset.zip...')
with zipfile.ZipFile('Dataset.zip', 'r') as zip_ref:
    zip_ref.extractall('dataset')
print('Done! Dataset extracted to dataset/')
"
```

## Current Status

- **File ID**: `1KWE2In_qXtCcbSG8_gvIEVuwtJO5PPnV`
- **Sharing Link**: `https://drive.google.com/file/d/1KWE2In_qXtCcbSG8_gvIEVuwtJO5PPnV/view?usp=drive_link`
- **Download attempts**: All failing with "Access denied"

## Testing Download Access

To test if permissions are correctly set, try this in an incognito browser:
```
https://drive.google.com/uc?export=download&id=1KWE2In_qXtCcbSG8_gvIEVuwtJO5PPnV
```

If this URL downloads the file in your browser, but programmatic tools fail, it may be due to:
- Google Drive API rate limits
- Large file size requiring confirmation
- Corporate/organizational restrictions on the account

## Large File Workaround

If the dataset is very large (>40MB), Google Drive requires a virus scan confirmation. Try:

```bash
# First, get the confirmation code
curl -sc /tmp/cookies "https://drive.google.com/uc?export=download&id=1KWE2In_qXtCcbSG8_gvIEVuwtJO5PPnV" > /dev/null

# Extract confirm code and download
CODE="$(awk '/_warning_/ {print $NF}' /tmp/cookies)"
curl -Lb /tmp/cookies "https://drive.google.com/uc?export=download&confirm=${CODE}&id=1KWE2In_qXtCcbSG8_gvIEVuwtJO5PPnV" -o Dataset.zip
```

## Next Steps

Please try Option 1 (fix Google Drive permissions) following all steps including the incognito test. If that doesn't work, let me know and we can switch to an alternative hosting method.
