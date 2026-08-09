# File Organizer

A simple Python script that organizes files into folders based on file extension.

## Features
- Moves files into extension-based folders
- Creates folders automatically
- Handles files with no extension
- Renames duplicates safely

## Example
If the folder contains:

- test.txt
- photo.jpg
- script.py

The script organizes them into:

- txt/test.txt
- jpg/photo.jpg
- py/script.py

## How to run
```bash
python file_organizer.py <folder_path>
```
## Requirements
No external dependencies — uses only Python's standard library.