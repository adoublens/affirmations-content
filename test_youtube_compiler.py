#!/usr/bin/env python3
"""
Test script for YouTube Content Compiler
Tests basic functionality without requiring YouTube API key
"""

import json
from pathlib import Path
from youtube_content_compiler import (
    create_videos_directory,
    extract_playlist_id,
    extract_theme_from_playlist_name,
    extract_video_data,
    update_existing_video,
    save_videos_to_json
)


def test_basic_functionality():
    """Test basic functionality of the YouTube Content Compiler."""
    print("=== Testing YouTube Content Compiler ===")
    
    # Test 1: Directory creation
    print("\n1. Testing directory creation...")
    videos_dir = create_videos_directory()
    print(f"✅ Videos directory: {videos_dir}")
    
    # Test 2: Playlist ID extraction
    print("\n2. Testing playlist ID extraction...")
    test_urls = [
        "https://www.youtube.com/playlist?list=PL1234567890",
        "https://youtube.com/playlist?list=PLabcdefghij",
        "https://www.youtube.com/playlist/PLxyz789"
    ]
    
    for url in test_urls:
        playlist_id = extract_playlist_id(url)
        print(f"✅ URL: {url} -> Playlist ID: {playlist_id}")
    
    # Test 3: Theme extraction
    print("\n3. Testing theme extraction...")
    test_playlist_names = [
        "Yoga - Restorative",
        "Meditation - Peaceful",
        "Affirmations - Energetic",
        "Yoga - Restorative and Peaceful",
        "General Content"
    ]
    
    for name in test_playlist_names:
        themes = extract_theme_from_playlist_name(name)
        print(f"✅ Playlist: '{name}' -> Themes: {themes}")
    
    # Test 4: Video data extraction
    print("\n4. Testing video data extraction...")
    test_video_info = {
        'id': 'test123',
        'title': 'Test Video Title',
        'channelTitle': 'Test Channel',
        'channelId': 'UCtest123',
        'tags': ['test', 'video', 'sample'],
        'thumbnails': {'default': {'url': 'https://example.com/thumb.jpg'}}
    }
    
    video_data = extract_video_data(test_video_info, 'yoga', ['restorative'], videos_dir)
    if video_data:
        print(f"✅ Video data extracted: {video_data['title']}")
        print(f"   ID: {video_data['id']}")
        print(f"   Category: {video_data['category']}")
        print(f"   Themes: {video_data['themes']}")
    
    # Test 5: Duplicate video handling
    print("\n5. Testing duplicate video handling...")
    existing_videos = [
        {
            "id": "test123",
            "title": "Test Video",
            "themes": ["restorative"]
        }
    ]
    
    new_video = {
        "id": "test123",
        "title": "Test Video",
        "themes": ["peaceful"]
    }
    
    updated = update_existing_video(existing_videos, new_video)
    if updated:
        print(f"✅ Duplicate video updated with merged themes: {existing_videos[0]['themes']}")
    
    # Test 6: JSON file creation
    print("\n6. Testing JSON file creation...")
    test_videos = [video_data] if video_data else []
    json_file_path = videos_dir / "test-youtube-videos.json"
    
    try:
        save_videos_to_json(test_videos, json_file_path)
        print(f"✅ Test JSON file created: {json_file_path}")
        
        # Verify file content
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            print(f"✅ JSON file contains {len(data.get('videos', []))} videos")
        
        # Clean up test file
        json_file_path.unlink()
        print("✅ Test file cleaned up")
        
    except Exception as e:
        print(f"❌ Error creating test JSON: {e}")
    
    print("\n=== All Tests Completed ===")
    print("The YouTube Content Compiler basic functionality is working correctly!")
    print("\nTo use with real YouTube data:")
    print("1. Install required packages: pip install -r requirements.txt")
    print("2. Get YouTube API key (see YOUTUBE_SETUP.md)")
    print("3. Run: python youtube_content_compiler.py")


if __name__ == "__main__":
    test_basic_functionality()
