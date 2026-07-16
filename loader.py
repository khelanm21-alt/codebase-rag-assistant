import os

def load_code_files(repo_path="repo"):
    code_files = []

    for root, dirs, files in os.walk(repo_path):
        for file in files:
            if file.endswith((".py", ".js", ".java", ".cpp", ".ts")):
                full_path = os.path.join(root, file)
                
                try:
                    with open(full_path, "r", encoding="utf-8") as f:
                        code = f.read()
                        code_files.append((file, code))
                except:
                    pass

    return code_files


if __name__ == "__main__":
    files = load_code_files()
    print(f"Loaded {len(files)} code files")

    for name, _ in files[:5]:
        print(name)