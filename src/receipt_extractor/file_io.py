# file_io.py
import os
import base64

def encode_file(path):
    """Read a file and return its contents encoded as a base64 string.

    Args:
        path: Path to the file to be read.

    Returns:
        A base64-encoded string representing the file contents.
    """
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def list_files(dirpath):
    """Yield file names and paths for all files in a directory.

    Args:
        dirpath: Path to the directory to scan.

    Yields:
        Tuples of (filename, full_path) for each file in the directory.
    """
    for name in os.listdir(dirpath):
        path = os.path.join(dirpath, name)
        if os.path.isfile(path):
            yield name, path
