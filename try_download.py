#!/usr/bin/env python3
import requests
import sys

def download_file_from_google_drive(file_id, destination):
    """Download file from Google Drive handling large file confirmations"""

    URL = "https://docs.google.com/uc?export=download"

    session = requests.Session()

    response = session.get(URL, params={'id': file_id}, stream=True)
    token = get_confirm_token(response)

    if token:
        params = {'id': file_id, 'confirm': token}
        response = session.get(URL, params=params, stream=True)

    save_response_content(response, destination)

def get_confirm_token(response):
    """Extract confirmation token from response"""
    for key, value in response.cookies.items():
        if key.startswith('download_warning'):
            return value
    return None

def save_response_content(response, destination):
    """Save response content to file"""
    CHUNK_SIZE = 32768

    print(f"Status Code: {response.status_code}")
    print(f"Headers: {dict(response.headers)}")

    # Check if we got an error
    if response.status_code != 200:
        print(f"ERROR: HTTP {response.status_code}")
        print(f"Response text: {response.text[:500]}")
        sys.exit(1)

    # Check content type
    content_type = response.headers.get('content-type', '')
    print(f"Content-Type: {content_type}")

    if 'text/html' in content_type:
        print("WARNING: Received HTML instead of file")
        print(f"Response preview: {response.text[:500]}")
        sys.exit(1)

    total_size = 0
    with open(destination, "wb") as f:
        for chunk in response.iter_content(CHUNK_SIZE):
            if chunk:
                f.write(chunk)
                total_size += len(chunk)
                if total_size % (1024 * 1024) == 0:  # Print every MB
                    print(f"Downloaded: {total_size / (1024**2):.1f} MB", end='\r')

    print(f"\nTotal downloaded: {total_size / (1024**2):.2f} MB")

    if total_size < 1000:
        print(f"WARNING: File size is very small ({total_size} bytes)")
        with open(destination, 'r') as f:
            print(f"Content: {f.read()}")
        sys.exit(1)

if __name__ == "__main__":
    file_id = '1KWE2In_qXtCcbSG8_gvIEVuwtJO5PPnV'
    destination = 'Dataset.zip'

    print(f"Attempting to download file ID: {file_id}")
    print(f"Destination: {destination}")
    print("-" * 60)

    try:
        download_file_from_google_drive(file_id, destination)
        print("Download complete!")
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
