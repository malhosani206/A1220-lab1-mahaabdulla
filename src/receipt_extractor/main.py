# main.py
import json
import argparse
from . import file_io as io_mod
from . import gpt

def normalize_amount(value):
    """Normalize an amount string by removing '$' and converting to float.

    Args:
        value: The raw amount value from the model output.

    Returns:
        A float if conversion is successful, otherwise None.
    """
    if value is None:
        return None

    if isinstance(value, str):
        value = value.strip()
        if value.startswith("$"):
            value = value[1:]

    try:
        return float(value)
    except (ValueError, TypeError):
        return None



def process_directory(dirpath):
    """Process all files in a directory and extract receipt information.

    Iterates over files in the given directory, encodes each file,
    sends it to the language model, and collects the extracted data.

    Args:
        dirpath: Path to the directory containing receipt images.

    Returns:
        A dictionary mapping filenames to extracted receipt data.
    """
    results = {}
    for name, path in io_mod.list_files(dirpath):
        image_b64 = io_mod.encode_file(path)
        data = gpt.extract_receipt_info(image_b64)

        amount = normalize_amount(data.get("amount"))
        if amount is not None:
            data["amount"] = amount

        results[name] = data

    return results

def main():
    """Parse command-line arguments and run the receipt extraction workflow.

    Reads a directory path from the command line, processes all receipt
    images in the directory, and optionally prints the extracted data
    as formatted JSON.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("dirpath")
    parser.add_argument("--print", action="store_true")
    args = parser.parse_args()

    data = process_directory(args.dirpath)
    if args.print:
        print(json.dumps(data, indent=2))

if __name__ == "__main__":
    main()
