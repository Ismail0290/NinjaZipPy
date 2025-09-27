import os
from typing import List, Optional
import py7zr

def zip_paths(paths: List[str], output_archive: str):
    output_archive = os.path.abspath(output_archive)
    parent = os.path.dirname(output_archive) or "."
    os.makedirs(parent, exist_ok=True)

    with py7zr.SevenZipFile(output_archive, mode='w') as archive:
        for p in paths:
            p_abs = os.path.abspath(p)
            if not os.path.exists(p_abs):
                raise FileNotFoundError(f"Path not found: {p}")
            if os.path.isdir(p_abs):
                archive.writeall(p_abs, arcname=os.path.basename(p_abs))
            else:
                archive.write(p_abs, arcname=os.path.basename(p_abs))

def unzip_archive(archive_path: str, dest_dir: str, password: Optional[str] = None):
    archive_path = os.path.abspath(archive_path)
    dest_dir = os.path.abspath(dest_dir)

    if not os.path.exists(archive_path):
        raise FileNotFoundError(f"Archive not found: {archive_path}")

    os.makedirs(dest_dir, exist_ok=True)
    with py7zr.SevenZipFile(archive_path, mode='r', password=password) as archive:
        archive.extractall(path=dest_dir)
