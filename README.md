# YouTube MP3 Downloader

A batch YouTube-to-MP3 downloader that reads video URLs from a `links.txt` file and downloads them as high-quality MP3 audio files with embedded thumbnails and metadata.

## Features

- **Batch Download** — Process multiple YouTube URLs from a single text file
- **Best Quality Audio** — Downloads at the highest available audio quality
- **Auto Deduplication** — Skips duplicate URLs automatically
- **Metadata Embedding** — Adds title, artist, and thumbnail to each MP3
- **Error Resilience** — Continues downloading remaining videos if one fails
- **No Re-downloads** — Skips files that have already been downloaded
- **Background Mode** — Can run in the background while you work

## Prerequisites

- **Python 3.8+**
- **ffmpeg** (required by yt-dlp for audio conversion)

```bash
# Install ffmpeg (Ubuntu/Debian)
sudo apt install ffmpeg

# Install ffmpeg (macOS)
brew install ffmpeg
```

## Setup

1. **Clone or navigate to the project directory**

```bash
cd youtubedownloader
```

2. **Create and activate a virtual environment**

```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**

```bash
pip install yt-dlp
```

## Usage

### 1. Add YouTube URLs

Place one YouTube URL per line in `links.txt`:

```
https://youtu.be/bD4irESG0Jg
https://youtube.com/watch?v=xDiPgPVi9eo
https://youtu.be/5hMi9XgIdWs
```

### 2. Run the downloader

```bash
source venv/bin/activate
python3 download.py
```

### 3. Run in background (optional)

```bash
nohup python3 download.py > download.log 2>&1 &
```

### 4. Monitor progress

```bash
# View downloaded files
ls -lh downloads/

# Count downloaded files
ls downloads/*.mp3 | wc -l

# Check if the background process is still running
ps aux | grep "python3 download.py" | grep -v grep

# View the log
cat download.log
```

## Project Structure

```
youtubedownloader/
├── download.py         # Main download script
├── links.txt           # Input file — one YouTube URL per line
├── downloads/          # Output directory for MP3 files
├── venv/               # Python virtual environment (generated)
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## How It Works

The script uses **yt-dlp** (a feature-rich YouTube downloader) to:

1. Read all URLs from `links.txt`
2. Remove any duplicate URLs
3. For each unique URL:
   - Download the best available audio stream
   - Convert it to MP3 format (using ffmpeg)
   - Embed the video thumbnail as album art
   - Add metadata (title, uploader)
4. Save each file as `downloads/{video_title}.mp3`

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ffmpeg not found` | Install ffmpeg (see Prerequisites) |
| `externally-managed-environment` error | Use the virtual environment (`source venv/bin/activate`) |
| Download fails for a specific video | The video may be age-restricted, private, or unavailable |
| Slow downloads | YouTube may be throttling; try again later |

## License

This project is for personal/educational use only. Respect YouTube's Terms of Service and copyright laws when downloading content.