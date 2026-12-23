
from pathlib import Path
import json

EXTENSIONS = {
    ".lua", ".luau", ".json",
    ".blend", ".fbx", ".obj",
    ".png", ".jpg", ".jpeg",
    ".wav", ".ogg"
}

def audit_project(project):
    root = Path(project)

    if not root.is_dir():
        raise ValueError("Invalid project directory.")

    files = []
    total_bytes = 0

    for file in root.rglob("*"):
        if not file.is_file():
            continue

        if any(part in {
            ".git", "node_modules", "build", "dist"
        } for part in file.parts):
            continue

        if file.suffix.lower() not in EXTENSIONS:
            continue

        size = file.stat().st_size
        total_bytes += size

        files.append({
            "path": str(file.relative_to(root)),
            "extension": file.suffix.lower(),
            "bytes": size
        })

    result = {
        "project": str(root.resolve()),
        "file_count": len(files),
        "total_bytes": total_bytes,
        "files": files
    }

    return result


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("project")
    parser.add_argument("--output", default="project-audit.json")

    args = parser.parse_args()

    report = audit_project(args.project)

    Path(args.output).write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print("Project audit complete.")
    print("Files:", report["file_count"])
    print("Bytes:", report["total_bytes"])
