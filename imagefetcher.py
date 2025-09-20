import requests
import os
from urllib.parse import urlparse
import uuid
def main():
    print("welcome to ubuntu image fetcher")
    print("a tool for mindfully collecting images from the web\n")
    url = input("Please enter the image url:").strip()
    save_dir= "Fetch_images"
    os.makedirs(save_dir, exist_ok=True)
    try:
        response =requests.get(url, timeout=10)
        response.raise_for_status()
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"
            sav_path =os.path.join(save_dir, filename)
            with open(save_path, "wb") as file:
                file.write(response.content)
                print (f"successsfully fetched: {filename}")
                print(f" image saved to (save_path)\n")
                print(f"image saved to (saved_path)\n")
                print("connection strengthened. Community enriched. ")
            except requests.exceptions.requestException as e:
print(f"Could not fetch image.Error: {e}")
print("Respecting the connection limits. Please try again later.")
_name_=="__main__":
main()  

