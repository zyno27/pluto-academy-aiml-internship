import os
import urllib.request

def download_file(url, dest_path):
    print(f"Downloading {url} to {dest_path}...")
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    urllib.request.urlretrieve(url, dest_path)
    print(f"Downloaded successfully. Size: {os.path.getsize(dest_path)} bytes")

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Project 1: Netflix Dataset
    netflix_url = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2021/2021-04-20/netflix_titles.csv"
    netflix_dest = os.path.join(base_dir, "project_01_eda", "netflix_titles.csv")
    download_file(netflix_url, netflix_dest)
    
    # Project 2: Titanic Dataset
    titanic_url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
    titanic_dest = os.path.join(base_dir, "project_02_ml", "titanic.csv")
    download_file(titanic_url, titanic_dest)

if __name__ == "__main__":
    main()
