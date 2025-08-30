# YouTube Content Compiler Setup Guide

## Prerequisites

1. **Python 3.6+** installed on your system
2. **YouTube Data API v3** key
3. **Required Python packages**

## Step 1: Install Required Packages

Install the required Python packages:

```bash
pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib requests
```

Or install from requirements.txt:

```bash
pip install -r requirements.txt
```

## Step 2: Get YouTube Data API Key

### 1. Go to Google Cloud Console
- Visit: https://console.developers.google.com/
- Sign in with your Google account

### 2. Create a New Project (or select existing)
- Click on the project dropdown at the top
- Click "New Project"
- Enter a project name (e.g., "Affirmations Content Compiler")
- Click "Create"

### 3. Enable YouTube Data API v3
- In the left sidebar, click "APIs & Services" > "Library"
- Search for "YouTube Data API v3"
- Click on it and click "Enable"

### 4. Create Credentials
- In the left sidebar, click "APIs & Services" > "Credentials"
- Click "Create Credentials" > "API Key"
- Copy your API key (keep it secure!)

### 5. Restrict API Key (Recommended)
- Click on the pencil icon next to your API key
- Under "Application restrictions", select "None" or "HTTP referrers"
- Under "API restrictions", select "Restrict key"
- Select "YouTube Data API v3" from the dropdown
- Click "Save"

## Step 3: Set Up API Key

### Option 1: Environment Variable (Recommended)
**Windows:**
```cmd
set YOUTUBE_API_KEY=your_api_key_here
```

**Mac/Linux:**
```bash
export YOUTUBE_API_KEY=your_api_key_here
```

### Option 2: Enter Manually
The script will prompt you to enter the API key if it's not found in environment variables.

## Step 4: Test the Script

1. Run the script:
   ```bash
   python youtube_content_compiler.py
   ```

2. Enter a YouTube playlist URL when prompted
3. Select a category from the list
4. The script will process the playlist and extract video information

## Example Usage

```
=== YouTube Content Compiler for Affirmations ===

Found 0 existing videos in videos\youtube-videos.json

=== YouTube Content Compiler ===
Enter the YouTube playlist URL: https://www.youtube.com/playlist?list=PL1234567890

Available categories:
1. affirmations
2. bible
3. yoga
4. meditation
5. artsy-creative

Select category (1-5): 3

Extracted playlist ID: PL1234567890
Processing playlist: Yoga - Restorative
Detected themes: ['restorative']
Fetching playlist information...
Successfully saved 15 videos to videos\youtube-videos.json

=== Summary ===
Total videos in JSON: 15
New videos added: 15
Existing videos updated: 0
JSON file location: C:\git\tools\affirmations-content\videos\youtube-videos.json
```

## Output Structure

The script creates `videos/youtube-videos.json` with this structure:

```json
{
  "videos": [
    {
      "id": "ZgHo2xL3vX0",
      "title": "Powerful Positive Morning Affirmations ☀️ start your day w/ bright beautiful energy",
      "url": "https://www.youtube.com/watch?v=ZgHo2xL3vX0",
      "creator": "Lavendaire",
      "creatorChannel": "https://www.youtube.com/@Lavendaire",
      "category": "yoga",
      "themes": ["restorative"],
      "thumbnail": {
        "filename": "ZgHo2xL3vX0-thumbnail.jpg",
        "alt": "Thumbnail for Powerful Positive Morning Affirmations ☀️ start your day w/ bright beautiful energy"
      },
      "tags": ["morning", "affirmations", "positive", "energy"],
      "active": true
    }
  ]
}
```

## Features

- ✅ **Automatic Theme Detection**: Extracts themes (restorative, peaceful, energetic) from playlist names
- ✅ **Duplicate Handling**: Merges themes for videos that appear in multiple playlists
- ✅ **Category Assignment**: Assigns videos to specified categories
- ✅ **Comprehensive Data**: Extracts video ID, title, URL, creator, thumbnail, tags, and more
- ✅ **JSON Output**: Creates properly formatted JSON files in the `videos/` directory

## Troubleshooting

### Common Issues

**"YouTube API client not available" error:**
- Install required packages: `pip install google-api-python-client`

**"Error 403: Check your API key and quota limits" error:**
- Verify your API key is correct
- Check if you've exceeded daily quota limits
- Ensure YouTube Data API v3 is enabled

**"Error 400: Invalid playlist ID or request" error:**
- Verify the playlist URL is correct and public
- Check if the playlist exists and is accessible

**"Playlist not found" error:**
- Ensure the playlist is public
- Check if the playlist ID was extracted correctly

### API Quota Limits

- **Free tier**: 10,000 units per day
- **Playlist operations**: ~1-2 units per request
- **Video operations**: ~1 unit per video
- **Monitor usage** in Google Cloud Console

## Security Notes

- Keep your API key secure and don't share it publicly
- Consider restricting the API key to specific domains/IPs
- Monitor API usage to avoid unexpected charges
- The API key is only used for reading public YouTube data
