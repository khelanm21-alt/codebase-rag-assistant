from git import Repo
import os

def clone_repo(repo_url, path="repo"):
    """
    Clones a GitHub repository to local folder
    """
    if os.path.exists(path):
        print("Repo already exists, skipping clone.")
        return path
    
    print("Cloning repository...")
    Repo.clone_from(repo_url, path)
    print("Repo cloned successfully!")

    return path


# Test (optional)
if __name__ == "__main__":
    repo_link = input("Enter GitHub repo URL: ")
    clone_repo(repo_link)

    