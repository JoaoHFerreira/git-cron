import os
import subprocess

def repo_has_changes(repo_path: str) -> bool:
    result = subprocess.run(
        ['git', 'status', '--porcelain'],
        cwd=repo_path,
        capture_output=True,
        text=True
    )
    return bool(result.stdout.strip())

def main():
    # Go one directory above current working directory
    parent_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))

    results = []

    for folder in os.listdir(parent_dir):
        folder_path = os.path.join(parent_dir, folder)
        if not os.path.isdir(folder_path):
            continue
        if folder == "git_cron":
            continue
        if not os.path.exists(os.path.join(folder_path, '.git')):
            results.append(f"{folder} FALSE")
            continue
        has_changes = repo_has_changes(folder_path)
        results.append(f"{folder} {'TRUE' if has_changes else 'FALSE'}")

    # Save results file in current working directory
    with open("folders_to_check", "w") as f:
        f.write("\n".join(results))

if __name__ == "__main__":
    main()
