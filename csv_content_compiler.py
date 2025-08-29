#!/usr/bin/env python3
"""
CSV Content Compiler for Affirmations App

This script extracts content from output_AFFIRMATIONS.CSV and formats it into
a JSON file with the specified structure.
"""

import csv
import json
import os
from pathlib import Path


def create_affirmations_directory():
    """Create the affirmations subdirectory if it doesn't exist."""
    affirmations_dir = Path("affirmations")
    affirmations_dir.mkdir(exist_ok=True)
    return affirmations_dir


def load_existing_affirmations(json_file_path):
    """Load existing affirmations from JSON file if it exists."""
    if json_file_path.exists():
        try:
            with open(json_file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('affirmations', [])
        except (json.JSONDecodeError, FileNotFoundError):
            print(f"Warning: Could not read existing {json_file_path}")
            return []
    return []


def extract_csv_content(csv_file_path):
    """Extract content from the CSV file."""
    affirmations = []
    
    if not csv_file_path.exists():
        print(f"Error: CSV file '{csv_file_path}' not found!")
        return affirmations
    
    try:
        with open(csv_file_path, 'r', encoding='utf-8') as csvfile:
            csv_reader = csv.reader(csvfile)
            
            for row_num, row in enumerate(csv_reader, 1):
                if len(row) < 7:  # Ensure we have enough columns
                    print(f"Warning: Row {row_num} has insufficient columns, skipping...")
                    continue
                
                try:
                    # Extract fields according to the mapping:
                    # Column 1 (index 0): ID number
                    # Column 3 (index 2): Affirmation text (quoted)
                    # Column 6 (index 5): Category
                    
                    affirmation_id = str(row[0]).strip()
                    text = row[2].strip().strip('"')  # Remove quotes if present
                    category = row[6].strip().lower()  # Convert to lowercase
                    
                    # Skip if essential fields are empty
                    if not affirmation_id or not text or not category:
                        print(f"Warning: Row {row_num} has empty essential fields, skipping...")
                        continue
                    
                    # Handle \n pattern - split text and move part after \n to author field
                    author = ""
                    if "\n" in text:
                        parts = text.split("\n", 1)
                        text = parts[0].strip()
                        if len(parts) > 1:
                            author = parts[1].strip()
                    
                    affirmation = {
                        "id": affirmation_id,
                        "text": text,
                        "author": author,
                        "category": category,
                        "themes": [],
                        "tags": [],
                        "image": {
                            "filename": "",
                            "alt": ""
                        },
                        "active": True
                    }
                    
                    affirmations.append(affirmation)
                    
                except IndexError as e:
                    print(f"Error processing row {row_num}: {e}")
                    continue
                except Exception as e:
                    print(f"Unexpected error processing row {row_num}: {e}")
                    continue
                    
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        return []
    
    return affirmations


def save_affirmations_to_json(affirmations, json_file_path):
    """Save affirmations to JSON file."""
    data = {
        "affirmations": affirmations
    }
    
    try:
        with open(json_file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Successfully saved {len(affirmations)} affirmations to {json_file_path}")
    except Exception as e:
        print(f"Error saving JSON file: {e}")


def main():
    """Main function to run the CSV content compiler."""
    print("=== CSV Content Compiler for Affirmations ===")
    print()
    
    # Create affirmations directory
    affirmations_dir = create_affirmations_directory()
    json_file_path = affirmations_dir / "affirmations.json"
    
    # Check if CSV file exists
    csv_file_path = Path("output_AFFIRMATIONS.CSV")
    
    if not csv_file_path.exists():
        print(f"Error: CSV file '{csv_file_path}' not found in current directory!")
        print("Please ensure 'output_AFFIRMATIONS.CSV' is in the same directory as this script.")
        return
    
    # Load existing affirmations
    existing_affirmations = load_existing_affirmations(json_file_path)
    print(f"Found {len(existing_affirmations)} existing affirmations in {json_file_path}")
    
    # Extract new affirmations from CSV
    print(f"Processing CSV file: {csv_file_path}")
    new_affirmations = extract_csv_content(csv_file_path)
    
    if not new_affirmations:
        print("No affirmations were extracted from the CSV file.")
        return
    
    print(f"Extracted {len(new_affirmations)} affirmations from CSV")
    
    # Combine existing and new affirmations
    all_affirmations = existing_affirmations + new_affirmations
    
    # Save to JSON file
    save_affirmations_to_json(all_affirmations, json_file_path)
    
    print()
    print("=== Summary ===")
    print(f"Total affirmations in JSON: {len(all_affirmations)}")
    print(f"New affirmations added: {len(new_affirmations)}")
    print(f"JSON file location: {json_file_path.absolute()}")


if __name__ == "__main__":
    main()
