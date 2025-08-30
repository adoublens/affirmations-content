#!/usr/bin/env python3
"""
YouTube Content Compiler for Affirmations App

This script extracts content from YouTube playlists and formats it into
a JSON file with the specified structure.

Requirements:
- YouTube Data API v3 key
- google-api-python-client package
"""

import json
import os
import re
import requests
from pathlib import Path
from urllib.parse import urlparse, parse_qs

try:
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    YOUTUBE_API_AVAILABLE = True
except ImportError:
    YOUTUBE_API_AVAILABLE = False
    print("Warning: YouTube API client not available. Install with: pip install google-api-python-client")


def create_videos_directory():
    """Create the videos subdirectory if it doesn't exist."""
    videos_dir = Path("videos")
    videos_dir.mkdir(exist_ok=True)
    
    # Create thumbnails subdirectory
    thumbnails_dir = videos_dir / "thumbnails"
    thumbnails_dir.mkdir(exist_ok=True)
    
    return videos_dir


def load_existing_videos(json_file_path):
    """Load existing videos from JSON file if it exists."""
    if json_file_path.exists():
        try:
            with open(json_file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('videos', [])
        except (json.JSONDecodeError, FileNotFoundError):
            print(f"Warning: Could not read existing {json_file_path}")
            return []
    return []


def extract_playlist_id(playlist_url):
    """Extract playlist ID from YouTube playlist URL."""
    try:
        # Handle different YouTube playlist URL formats
        if 'playlist?list=' in playlist_url:
            query_params = parse_qs(urlparse(playlist_url).query)
            return query_params.get('list', [None])[0]
        elif 'playlist' in playlist_url:
            # Try to extract from path
            path = urlparse(playlist_url).path
            if '/playlist/' in path:
                return path.split('/playlist/')[-1]
        return None
    except Exception as e:
        print(f"Error extracting playlist ID: {e}")
        return None


def extract_theme_from_playlist_name(playlist_name):
    """Extract theme from playlist name (restorative, peaceful, energetic)."""
    themes = ['restorative', 'peaceful', 'energetic']
    playlist_lower = playlist_name.lower()
    
    found_themes = []
    for theme in themes:
        if theme in playlist_lower:
            found_themes.append(theme)
    
    return found_themes


def download_thumbnail(thumbnail_url, video_id, videos_dir):
    """Download and save thumbnail image."""
    try:
        if not thumbnail_url:
            return None
            
        # Create thumbnails directory path
        thumbnails_dir = videos_dir / "thumbnails"
        
        # Determine file extension from URL
        if '.jpg' in thumbnail_url.lower():
            extension = '.jpg'
        elif '.png' in thumbnail_url.lower():
            extension = '.png'
        elif '.webp' in thumbnail_url.lower():
            extension = '.webp'
        else:
            extension = '.jpg'  # Default to jpg
        
        # Create filename
        filename = f"{video_id}-thumbnail{extension}"
        file_path = thumbnails_dir / filename
        
        # Download image
        response = requests.get(thumbnail_url, timeout=10)
        response.raise_for_status()
        
        # Save image
        with open(file_path, 'wb') as f:
            f.write(response.content)
        
        print(f"✅ Downloaded thumbnail: {filename}")
        return filename
        
    except Exception as e:
        print(f"❌ Error downloading thumbnail for {video_id}: {e}")
        return None


def get_youtube_api_key():
    """Get YouTube API key from environment variable or user input."""
    api_key = os.getenv('YOUTUBE_API_KEY')
    
    if not api_key:
        print("\nYouTube API key not found in environment variables.")
        print("You can set it with: set YOUTUBE_API_KEY=your_api_key_here")
        api_key = input("Enter your YouTube API key: ").strip()
        
        if not api_key:
            print("Error: API key is required to continue.")
            return None
    
    return api_key


def get_playlist_info(playlist_id, api_key):
    """Get playlist information using YouTube Data API."""
    if not YOUTUBE_API_AVAILABLE:
        print("Error: YouTube API client not available.")
        return None
    
    try:
        youtube = build('youtube', 'v3', developerKey=api_key)
        
        # Get playlist details
        playlist_response = youtube.playlists().list(
            part='snippet',
            id=playlist_id
        ).execute()
        
        if not playlist_response['items']:
            print(f"Error: Playlist with ID {playlist_id} not found.")
            return None
        
        playlist_info = playlist_response['items'][0]['snippet']
        playlist_title = playlist_info['title']
        
        print(f"Processing playlist: {playlist_title}")
        
        # Get playlist items (videos)
        videos = []
        next_page_token = None
        
        while True:
            playlist_items_response = youtube.playlistItems().list(
                part='snippet,contentDetails',
                playlistId=playlist_id,
                maxResults=50,
                pageToken=next_page_token
            ).execute()
            
            for item in playlist_items_response['items']:
                video_id = item['contentDetails']['videoId']
                snippet = item['snippet']
                
                # Get additional video details
                video_response = youtube.videos().list(
                    part='snippet,statistics',
                    id=video_id
                ).execute()
                
                if video_response['items']:
                    video_snippet = video_response['items'][0]['snippet']
                    
                    video_data = {
                        'id': video_id,
                        'title': video_snippet['title'],
                        'channelTitle': video_snippet['channelTitle'],
                        'channelId': video_snippet['channelId'],
                        'tags': video_snippet.get('tags', []),
                        'description': video_snippet.get('description', ''),
                        'publishedAt': video_snippet.get('publishedAt', ''),
                        'thumbnails': video_snippet.get('thumbnails', {})
                    }
                    videos.append(video_data)
            
            next_page_token = playlist_items_response.get('nextPageToken')
            if not next_page_token:
                break
        
        return {
            'title': playlist_title,
            'videos': videos
        }
        
    except HttpError as e:
        print(f"YouTube API error: {e}")
        if e.resp.status == 403:
            print("Error 403: Check your API key and quota limits.")
        elif e.resp.status == 400:
            print("Error 400: Invalid playlist ID or request.")
        return None
    except Exception as e:
        print(f"Error fetching playlist information: {e}")
        return None


def extract_video_data(video_info, category, themes, videos_dir):
    """Extract video data and format it according to specifications."""
    try:
        # Get thumbnail URL (prefer medium size, then high, then default)
        thumbnails = video_info.get('thumbnails', {})
        thumbnail_url = ""
        if 'medium' in thumbnails:
            thumbnail_url = thumbnails['medium']['url']
        elif 'high' in thumbnails:
            thumbnail_url = thumbnails['high']['url']
        elif 'default' in thumbnails:
            thumbnail_url = thumbnails['default']['url']
        
        # Download thumbnail image
        thumbnail_filename = download_thumbnail(thumbnail_url, video_info.get('id', ''), videos_dir)
        
        video_data = {
            "id": video_info.get("id", ""),
            "title": video_info.get("title", ""),
            "url": f"https://www.youtube.com/watch?v={video_info.get('id', '')}",
            "creator": video_info.get("channelTitle", ""),
            "creatorChannel": f"https://www.youtube.com/@{video_info.get('channelId', '')}",
            "category": category,
            "themes": themes,
            "thumbnail": {
                "filename": thumbnail_filename or f"{video_info.get('id', '')}-thumbnail.jpg",
                "alt": f"Thumbnail for {video_info.get('title', '')}"
            },
            "tags": video_info.get("tags", []),
            "active": True
        }
        
        return video_data
    except Exception as e:
        print(f"Error extracting video data: {e}")
        return None


def update_existing_video(existing_videos, new_video):
    """Update existing video with new themes if video ID already exists."""
    for existing_video in existing_videos:
        if existing_video["id"] == new_video["id"]:
            # Merge themes
            existing_themes = set(existing_video["themes"])
            new_themes = set(new_video["themes"])
            merged_themes = list(existing_themes.union(new_themes))
            
            existing_video["themes"] = merged_themes
            print(f"Updated existing video '{existing_video['title']}' with themes: {merged_themes}")
            return True
    
    return False


def save_videos_to_json(videos, json_file_path):
    """Save videos to JSON file."""
    data = {
        "videos": videos
    }
    
    try:
        with open(json_file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Successfully saved {len(videos)} videos to {json_file_path}")
    except Exception as e:
        print(f"Error saving JSON file: {e}")


def get_user_input():
    """Get user input for playlist URL and category."""
    print("=== YouTube Content Compiler ===")
    print()
    
    # Get playlist URL
    while True:
        playlist_url = input("Enter the YouTube playlist URL: ").strip()
        if playlist_url:
            break
        print("Please enter a valid playlist URL.")
    
    # Get category
    categories = ['affirmations', 'bible', 'yoga', 'meditation', 'artsy-creative']
    print("\nAvailable categories:")
    for i, category in enumerate(categories, 1):
        print(f"{i}. {category}")
    
    while True:
        try:
            choice = int(input(f"\nSelect category (1-{len(categories)}): "))
            if 1 <= choice <= len(categories):
                category = categories[choice - 1]
                break
            else:
                print(f"Please enter a number between 1 and {len(categories)}.")
        except ValueError:
            print("Please enter a valid number.")
    
    return playlist_url, category


def main():
    """Main function to run the YouTube content compiler."""
    print("=== YouTube Content Compiler for Affirmations ===")
    print()
    
    if not YOUTUBE_API_AVAILABLE:
        print("Error: Required packages not installed.")
        print("Install with: pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib")
        return
    
    # Create videos directory
    videos_dir = create_videos_directory()
    json_file_path = videos_dir / "youtube-videos.json"
    
    # Load existing videos
    existing_videos = load_existing_videos(json_file_path)
    print(f"Found {len(existing_videos)} existing videos in {json_file_path}")
    
    # Get user input
    playlist_url, category = get_user_input()
    
    # Extract playlist ID
    playlist_id = extract_playlist_id(playlist_url)
    if not playlist_id:
        print("Error: Could not extract playlist ID from URL.")
        print("Please ensure the URL is a valid YouTube playlist URL.")
        return
    
    print(f"\nExtracted playlist ID: {playlist_id}")
    
    # Get API key
    api_key = get_youtube_api_key()
    if not api_key:
        return
    
    # Get playlist information
    print(f"Fetching playlist information...")
    playlist_info = get_playlist_info(playlist_id, api_key)
    
    if not playlist_info:
        print("Error: Could not fetch playlist information.")
        return
    
    # Extract themes from playlist name
    playlist_name = playlist_info.get("title", "")
    themes = extract_theme_from_playlist_name(playlist_name)
    print(f"Detected themes: {themes if themes else 'None'}")
    
    # Process videos
    new_videos = []
    updated_count = 0
    
    for video_info in playlist_info.get("videos", []):
        video_data = extract_video_data(video_info, category, themes, videos_dir)
        if video_data:
            # Check if video already exists
            if update_existing_video(existing_videos, video_data):
                updated_count += 1
            else:
                new_videos.append(video_data)
    
    # Combine existing and new videos
    all_videos = existing_videos + new_videos
    
    # Save to JSON file
    save_videos_to_json(all_videos, json_file_path)
    
    print()
    print("=== Summary ===")
    print(f"Total videos in JSON: {len(all_videos)}")
    print(f"New videos added: {len(new_videos)}")
    print(f"Existing videos updated: {updated_count}")
    print(f"JSON file location: {json_file_path.absolute()}")


if __name__ == "__main__":
    main()
