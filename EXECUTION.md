# CSV Content Compiler - Execution Guide

## Prerequisites

- Python 3.6 or higher installed on your system
- `output_AFFIRMATIONS.CSV` file ready to process

## Step-by-Step Execution

### 1. Prepare Your Files

Ensure you have these files in the same directory:
- `csv_content_compiler.py` (the script)
- `output_AFFIRMATIONS.CSV` (your data file)

### 2. Open Command Prompt/Terminal

**Windows:**
- Press `Win + R`, type `cmd`, press Enter
- Navigate to your project directory:
  ```cmd
  cd C:\git\tools\affirmations-content
  ```

**Mac/Linux:**
- Open Terminal
- Navigate to your project directory:
  ```bash
  cd /path/to/affirmations-content
  ```

### 3. Verify Python Installation

Check if Python is installed:
```bash
python --version
```

If you get an error, try:
```bash
python3 --version
```

### 4. Run the Script

**Windows:**
```cmd
python csv_content_compiler.py
```

**Mac/Linux:**
```bash
python3 csv_content_compiler.py
```

### 5. Expected Output

You should see output similar to:
```
=== CSV Content Compiler for Affirmations ===

Found 0 existing affirmations in affirmations\affirmations.json
Processing CSV file: output_AFFIRMATIONS.CSV
Extracted 8 affirmations from CSV
Successfully saved 8 affirmations to affirmations\affirmations.json

=== Summary ===
Total affirmations in JSON: 8
New affirmations added: 8
JSON file location: C:\git\tools\affirmations-content\affirmations\affirmations.json
```

### 6. Check Results

The script will create:
- `affirmations/` folder (if it doesn't exist)
- `affirmations/affirmations.json` file with your data

## Troubleshooting

### Common Issues

**"CSV file not found" error:**
- Ensure `output_AFFIRMATIONS.CSV` is in the same directory as the script
- Check the filename spelling (case-sensitive)

**"Python not found" error:**
- Install Python from [python.org](https://python.org)
- Add Python to your system PATH

**Permission errors:**
- Run command prompt as Administrator (Windows)
- Check folder permissions

**CSV parsing errors:**
- Ensure your CSV has at least 7 columns
- Check that columns 1, 3, and 6 contain the required data

### File Structure After Execution

```
affirmations-content/
├── csv_content_compiler.py
├── output_AFFIRMATIONS.CSV
├── affirmations/
│   └── affirmations.json  ← Your output file
└── EXECUTION.md
```

## Running Multiple Times

The script is designed to append new content to existing JSON files. Each time you run it:
- Existing affirmations are preserved
- New affirmations are added
- Duplicate IDs are handled gracefully

## Need Help?

If you encounter issues:
1. Check the error message carefully
2. Verify your CSV file format matches the expected structure
3. Ensure Python is properly installed
4. Check file permissions and paths
