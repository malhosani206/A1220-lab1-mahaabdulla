# Receipt Extractor

This project reads receipt images from a folder, sends each image to an LLM (OpenAI API), extracts:
- date
- amount
- vendor
- category

It prints a JSON object where each key is the filename and the value is the extracted fields.

## Setup

1. Create and activate a virtual environment:
   - python3 -m venv .venv
   - source .venv/bin/activate

2. Install dependencies:
   - pip install -r requirements.txt

3. Set your OpenAI API key:
   - export OPENAI_API_KEY="YOUR_KEY_HERE"

## Run

From the `app/` folder:

- Using Make:
  - make run

- Or directly:
  - PYTHONPATH=src python3 -m receipt_extractor.main receipts --print
