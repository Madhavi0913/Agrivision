import urllib.request
import os

os.makedirs("datasets/samples", exist_ok=True)

# Wikimedia blocks default user agents, so we spoof a standard browser
opener = urllib.request.build_opener()
opener.addheaders = [('User-agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')]
urllib.request.install_opener(opener)

urls = {
    "datasets/samples/early_blight_sample.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7b/Tomato_early_blight.jpg/800px-Tomato_early_blight.jpg",
    "datasets/samples/healthy_sample.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/14/Tomato_Leaves.jpg/800px-Tomato_Leaves.jpg"
}

for path, url in urls.items():
    if not os.path.exists(path):
        try:
            print(f"Downloading {path}...")
            urllib.request.urlretrieve(url, path)
        except Exception as e:
            print(f"Failed to download {path}: {e}")
            
print("Finished setting up datasets/samples!")
