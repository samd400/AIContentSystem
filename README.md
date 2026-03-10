# AI Content System

An autonomous AI-powered system that automatically generates, produces, and publishes YouTube Shorts using Google Gemini AI.

## How It Works

```
Trending Topic → AI Script → Voice + Subtitles + Thumbnail → Video → YouTube Upload
```

1. **Idea Generation** – Gemini AI creates a viral video concept
2. **Script Writing** – Gemini writes a 30-second engaging script
3. **Title & Description** – SEO-optimized with AI
4. **Voice Generation** – Text-to-speech narration (pyttsx3)
5. **Subtitles** – Auto-generated SRT file
6. **Thumbnail** – AI-generated image via Pollinations
7. **Video Rendering** – FFmpeg combines audio + background + subtitles
8. **YouTube Upload** – Published via YouTube Data API v3

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Install FFmpeg

Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to your system PATH.

### 3. Configure credentials

```bash
cp .env.example .env
```

Edit `.env` and fill in:
- `GEMINI_API_KEY` – from [Google AI Studio](https://aistudio.google.com/)
- `YOUTUBE_API_KEY` – from [Google Cloud Console](https://console.cloud.google.com/)
- `AFFILIATE_LINK` – your affiliate/monetization link (optional)

### 4. Set up YouTube OAuth

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a project and enable **YouTube Data API v3**
3. Create OAuth 2.0 credentials (Desktop App)
4. Download and save as `client_secret.json` in the project root
5. Run once to authenticate: `python run_master_system.py`
   A browser window will open – sign in and authorize the app.
   A `token.pickle` file will be saved for future runs.

### 5. Add a background video

Place a background video at:
```
media/background.mp4
```

## Run

```bash
python run_master_system.py
```

## Automate with N8N

Import `master_workflow.json` into your N8N instance to run the system automatically every 24 hours.

## Project Structure

```
AIContentSystem/
├── brain/              # AI content generation (Gemini)
│   ├── idea_generator.py
│   ├── script_generator.py
│   ├── title_generator.py
│   ├── description_generator.py
│   ├── hashtag_generator.py
│   └── monetization_generator.py
├── media/              # Media production
│   ├── voice_generator.py
│   ├── subtitle_generator.py
│   ├── thumbnail_generator.py
│   └── video_renderer.py
├── publisher/          # Platform publishing
│   ├── youtube_upload.py
│   ├── instagram_upload.py
│   └── facebook_upload.py
├── analytics/          # Performance tracking
│   ├── youtube_analytics.py
│   ├── performance_analyzer.py
│   └── revenue_optimizer.py
├── trends/             # Trend detection
│   ├── google_trends.py
│   ├── youtube_trends.py
│   └── trend_selector.py
├── storage/            # Generated output files
├── temp/               # Temporary files
├── config.py           # Configuration (reads from .env)
├── run_master_system.py # Main entry point
├── master_workflow.json # N8N automation workflow
├── requirements.txt
├── .env.example
└── .gitignore
```

## Security

- **Never commit** `.env`, `client_secret.json`, or `token.pickle` — all are in `.gitignore`
- API keys are loaded from environment variables only
- Rotate your keys if they were ever committed to version control

## Optional: Instagram & Facebook

Set the following in `.env` to enable additional platforms:

```
INSTAGRAM_ACCESS_TOKEN=...
INSTAGRAM_USER_ID=...
FACEBOOK_ACCESS_TOKEN=...
FACEBOOK_PAGE_ID=...
```
