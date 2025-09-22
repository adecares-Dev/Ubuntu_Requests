# Fetched Image Downloader

A simple Python script to fetch an image from any valid URL and save it to your computer. Images are stored in a dedicated folder, and the script automatically handles filename extraction or generates a unique name when needed.

## Features

- Download images from any accessible URL
- Automatically extracts the filename from the URL or generates a unique name
- Saves images to a folder (`Fetched_Images`) for easy organization
- Handles various errors gracefully (HTTP errors, connection issues, timeouts)
- Clear success and error messages

## Requirements

- Python 3.7+
- [requests](https://pypi.org/project/requests/)

## Installation

1. **Clone the repository** (if you haven’t already):

   ```bash
   git clone https://github.com/adecares-Dev/Ubuntu_Requests.git
   cd Ubuntu_Requests
   ```

2. **Install dependencies**:

   ```bash
   pip install requests
   ```

## Usage

Run the script from the command line:

```bash
python <script_name>.py
```

Replace `<script_name>.py` with the actual filename (e.g., `fetch_image.py`).

When prompted, enter the image URL:

```
Enter an image URL: https://example.com/image.jpg
```

The image will be saved in the `Fetched_Images` directory.

## How It Works

- **get_filename_from_url(url)**: Extracts a filename from the URL. If the URL doesn’t contain a valid filename, generates one using a UUID.
- **fetch_and_save_image(url)**: Downloads the image and saves it in binary mode to the designated folder. Handles errors and prints informative messages.

## Example

```python
Enter an image URL: https://via.placeholder.com/150
✅ Image saved successfully as Fetched_Images/150
```

## Error Handling

- HTTP errors (e.g., 404, 403) are reported
- Connection errors (e.g., no internet) are handled
- Timeouts are managed
- Unexpected errors are reported with details

## Customization

- Change the `SAVE_DIR` variable to use a different folder for saving images.

## License

This project is licensed under the MIT License.

---

**Feel free to modify the README to fit your project’s structure or personal preferences!**
