import os
import requests
from urllib.parse import urlparse
import uuid

# Directory for storing images
SAVE_DIR = "Fetched_Images"


def get_filename_from_url(url: str) -> str:
    """
    Extract a filename from the URL.
    If none exists, generate a unique filename.
    """
    path = urlparse(url).path
    filename = os.path.basename(path)

    if not filename or "." not in filename:
        # If filename is missing or has no extension, generate one
        filename = f"image_{uuid.uuid4().hex}.jpg"

    return filename


def fetch_and_save_image(url: str):
    """
    Fetch image from the provided URL and save it.
    """
    try:
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # raise for HTTP errors

        # Ensure directory exists
        os.makedirs(SAVE_DIR, exist_ok=True)

        # Get filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(SAVE_DIR, filename)

        # Save image in binary mode
        with open(filepath, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f"✅ Image saved successfully as {filepath}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    url = input("Enter an image URL: ").strip()
    fetch_and_save_image(url)
