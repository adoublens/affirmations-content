# Affirmations Content Compiler

This project contains two Python scripts for extracting and formatting content for an affirmations app:

1. **CSV Content Compiler** - Extracts affirmations from CSV files
2. **YouTube Content Compiler** - Extracts video information from YouTube playlists

## CSV Content Compiler

### Usage

1. Place your `output_AFFIRMATIONS.CSV` file in the same directory as the script
2. Run the script:
   ```bash
   python csv_content_compiler.py
   ```

### What it does

- Reads `output_AFFIRMATIONS.CSV` from the current directory
- Extracts ID, text, and category from specified columns
- Converts categories to lowercase
- Creates/updates `affirmations/affirmations.json`
- Appends new content to existing JSON file

### CSV Format Expected

The script expects these columns:
- Column 1 (index 0): ID number
- Column 3 (index 2): Affirmation text
- Column 6 (index 5): Category

### Output

Creates `affirmations/affirmations.json` with the structure:
```json
{
  "affirmations": [
    {
      "id": "11",
      "text": "I am becoming more healthier each and every passing minute.",
      "author": "",
      "category": "health",
      "themes": [],
      "tags": [],
      "image": {
        "filename": "",
        "alt": ""
      },
      "active": true
    }
  ]
}
```

## YouTube Content Compiler

### Usage

1. Install required packages: `pip install -r requirements.txt`
2. Get a YouTube Data API v3 key (see `YOUTUBE_SETUP.md`)
3. Run the script:
   ```bash
   python youtube_content_compiler.py
   ```

### What it does

- Processes YouTube playlist URLs
- Extracts video information using YouTube Data API
- Auto-detects themes (restorative, peaceful, energetic) from playlist names
- Creates/updates `videos/youtube-videos.json`
- Handles duplicate videos by merging themes
- Supports all specified categories: affirmations, bible, yoga, meditation, artsy-creative

### Setup Required

- YouTube Data API v3 key from Google Cloud Console
- Python packages: google-api-python-client, google-auth-httplib2, google-auth-oauthlib

See `YOUTUBE_SETUP.md` for detailed setup instructions.

## Requirements

- Python 3.6+
- No external dependencies for CSV compiler
- YouTube compiler will require additional packages (TBD)

## File Structure

```
affirmations-content/
├── csv_content_compiler.py
├── youtube_content_compiler.py
├── requirements.txt
├── README.md
├── EXECUTION.md
├── YOUTUBE_SETUP.md
├── affirmations/
│   └── affirmations.json
└── videos/
    └── youtube-videos.json
```
