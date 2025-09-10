import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # Prompt user for image URL
    image_url = input("Enter the image URL: ").strip()

    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch the image from the web
        response = requests.get(image_url, stream=True)
        response.raise_for_status()  # raise HTTPError for bad responses

        # Extract filename from the URL
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)

        # If no filename in URL, generate one
        if not filename:
            filename = "downloaded_image.jpg"

        # Full path to save the image
        filepath = os.path.join(save_dir, filename)

        # Save the image in binary mode
        with open(filepath, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f"Image successfully fetched and saved as: {filepath}")

    except requests.exceptions.MissingSchema:
        print("Invalid URL. Please include http:// or https://")
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"Request failed: {req_err}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    fetch_image()
