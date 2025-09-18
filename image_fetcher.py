import requests
import tempfile
import os

def get_images(query: str, count: int = 3) -> list[str]:
    """
    Fetch random images (placeholder API: Picsum).
    Returns list of file paths.
    """
    files = []
    for i in range(count):
        url = "https://picsum.photos/1280/720"
        response = requests.get(url)
        img_file = tempfile.mktemp(suffix=".jpg")
        with open(img_file, "wb") as f:
            f.write(response.content)
        files.append(img_file)
    return files
