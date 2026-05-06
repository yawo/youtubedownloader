#!/usr/bin/env python3
"""
YouTube-to-MP3 Downloader
Downloads all URLs from links.txt as MP3 files using yt-dlp.
"""

import subprocess
import os
import sys
from pathlib import Path

LINKS_FILE = "links.txt"
OUTPUT_DIR = "downloads"

def download_mp3(url, output_dir):
    """Download a single YouTube video as MP3."""
    cmd = [
        sys.executable, "-m", "yt_dlp",
        "-x",                          # Extract audio
        "--audio-format", "mp3",       # Convert to MP3
        "--audio-quality", "0",        # Best quality (0 = best)
        "-o", f"{output_dir}/%(title)s.%(ext)s",
        "--embed-thumbnail",           # Embed thumbnail in MP3
        "--add-metadata",              # Add metadata
        "--no-playlist",               # Only download single video
        "--ignore-errors",             # Skip errors and continue
        "--no-overwrites",             # Skip if already downloaded
        "--print", "after_move:filepath",
        url
    ]
    
    print(f"\n{'='*70}")
    print(f"Downloading: {url}")
    print(f"{'='*70}")
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        if result.stdout.strip():
            for line in result.stdout.strip().split('\n'):
                if line:
                    print(f"  ✓ Saved: {line}")
        else:
            print(f"  ✓ Already downloaded (or couldn't extract title)")
        return True
    else:
        print(f"  ✗ Failed: {url}")
        if result.stderr:
            # Print only the last few lines for clarity
            lines = result.stderr.strip().split('\n')
            for line in lines[-3:]:
                print(f"    {line}")
        return False

def main():
    links_path = Path(LINKS_FILE)
    if not links_path.exists():
        print(f"Error: {LINKS_FILE} not found!")
        sys.exit(1)
    
    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(exist_ok=True)
    
    # Read all URLs (strip whitespace, skip empty lines)
    with open(links_path) as f:
        urls = [line.strip() for line in f if line.strip()]
    
    if not urls:
        print("No URLs found in links.txt")
        sys.exit(0)
    
    # Remove duplicates while preserving order
    seen = set()
    unique_urls = []
    for url in urls:
        if url not in seen:
            seen.add(url)
            unique_urls.append(url)
    
    duplicates_removed = len(urls) - len(unique_urls)
    print(f"Found {len(urls)} URLs ({len(unique_urls)} unique, {duplicates_removed} duplicates skipped)")
    print(f"Output directory: {output_dir.resolve()}")
    print(f"Starting download...\n")
    
    successful = 0
    failed = 0
    
    for i, url in enumerate(unique_urls, 1):
        print(f"\n[{i}/{len(unique_urls)}]")
        if download_mp3(url, output_dir):
            successful += 1
        else:
            failed += 1
    
    print(f"\n{'='*70}")
    print(f"Download complete!")
    print(f"  ✓ Successful: {successful}")
    print(f"  ✗ Failed: {failed}")
    print(f"  📁 Output: {output_dir.resolve()}")
    print(f"{'='*70}")

if __name__ == "__main__":
    main()