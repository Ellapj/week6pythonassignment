import requests
import os
import hashlib
from urllib.parse import urlparse

def get_file_hash(content):
    """Generate a SHA-256 hash of the file content to detect duplicates."""
    return hashlib.sha256(content).hexdigest()

def download_image(url, downloaded_hashes):
    """Download a single image with safety checks and duplicate prevention."""
    try:
        # Send GET request (stream=True handles large files better)
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise error for bad status codes (e.g., 404, 500)

        # 1. Check Content-Type to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (not an image): {url}")
            return

        # 2. Check Content-Length to avoid very large files (>10MB here)
        content_length = response.headers.get("Content-Length")
        if content_length and int(content_length) > 10_000_000:
            print(f"✗ Skipped (file too large): {url}")
            return

        # Read full content into memory
        content = response.content

        # 3. Prevent duplicate downloads by hashing file content
        file_hash = get_file_hash(content)
        if file_hash in downloaded_hashes:
            print(f"✗ Duplicate skipped: {url}")
            return
        downloaded_hashes.add(file_hash)

        # 4. Extract filename from URL, or use a default name
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
        filepath = os.path.join("Fetched_Images", filename)

        # 5. Avoid overwriting existing files → add a counter if needed
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(filepath):
            filepath = os.path.join("Fetched_Images", f"{base}_{counter}{ext}")
            counter += 1

        # 6. Save image to disk
        with open(filepath, 'wb') as f:
            f.write(content)

        print(f"✓ Downloaded: {filename}")
        print(f"  Saved to: {filepath}")

    except requests.exceptions.RequestException as e:
        # Handles network issues (timeout, DNS failure, connection error, etc.)
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        # Handles unexpected errors (permissions, invalid path, etc.)
        print(f"✗ Error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Create directory to store images if it doesn't already exist
    os.makedirs("Fetched_Images", exist_ok=True)

    # Get multiple URLs from user input (comma-separated)
    urls = input("Enter image URLs (separated by commas): ").split(",")

    # Keep track of downloaded file hashes to avoid duplicates
    downloaded_hashes = set()

    # Download each image one by one
    for url in [u.strip() for u in urls if u.strip()]:
        download_image(url, downloaded_hashes)

    print("\n✓ Connection strengthened. ✓ Community enriched.")

if __name__ == "__main__":
    main()
