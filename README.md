# Video Processing & Automation Pipeline

**Project Date**: 2023

A Python-based automation pipeline for processing videos, generating previews, and managing content distribution across multiple platforms. This project demonstrates skills in API integration, video processing, web automation, and workflow orchestration.

## 🚀 Features

- **Video Processing**: Automated video preview generation using FFmpeg
- **API Integration**: Seamless integration with multiple third-party APIs (RedGifs, Reddit, Linkvertise)
- **Content Management**: Automated parsing and organization of media files
- **Workflow Automation**: End-to-end pipeline from download to distribution
- **Error Handling**: Robust error handling and logging mechanisms

## 🛠️ Technologies

- **Python 3.x**: Core programming language
- **FFmpeg**: Video processing and manipulation
- **PRAW**: Reddit API wrapper for automated posting
- **MoviePy**: Video editing and processing
- **Requests**: HTTP library for API interactions
- **YAML**: Configuration management
- **Subprocess**: System command execution

## 📋 Prerequisites

- Python 3.7+
- FFmpeg installed and accessible in PATH
- Cyberdrop-DL (for media downloading)
- API credentials for:
  - RedGifs
  - Reddit (OAuth application)
  - Linkvertise (optional)

## 🔧 Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/video-automation-pipeline.git
cd video-automation-pipeline
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Install FFmpeg (if not already installed):
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
```

4. Set up configuration files:
```bash
cp linkvertVentureConfig.example.yaml linkvertVentureConfig.yaml
cp config.example.yaml config.yaml
```

5. Edit `linkvertVentureConfig.yaml` and `config.yaml` with your API credentials.

## 📖 Usage

### Basic Workflow

1. **Prepare URLs**: Add media URLs to `URLs.txt`

2. **Run the pipeline**:
```bash
python main.py
```

The pipeline will:
- Download media files using Cyberdrop-DL
- Parse download logs to extract video information
- Generate monetized links for each video
- Create preview clips from full videos
- Upload previews to RedGifs
- Optionally post to Reddit with automated comments

### Individual Components

#### Video Preview Generation
```python
from videoPreviewGenerator import cutVideo

# Generate a 7-second preview starting at 3 seconds
preview_file = cutVideo("video.mp4", beginning=3, duration=7)
```

#### Link Monetization
```python
from linkvertisationBot import linkvertiseLink, splitUrl

# Create monetized link
monetized_url = linkvertiseLink("https://example.com/video.mp4")
# Split URL for posting (avoids spam filters)
split_url = splitUrl(monetized_url)
```

#### RedGifs Upload
```python
from redgifUploader import uploadFile

# Upload video preview
gif_url = uploadFile("previews/video_preview.mp4", token)
```

## 📁 Project Structure

```
.
├── main.py                      # Main orchestration script
├── cyberdropLinkParser.py      # Parse download logs and extract video info
├── linkvertisationBot.py        # Generate monetized links
├── videoPreviewGenerator.py     # Video processing and preview generation
├── redgifUploader.py           # RedGifs API integration
├── redditPostCreator.py        # Reddit automation
├── config.yaml                  # Cyberdrop-DL configuration
├── linkvertVentureConfig.yaml   # Application configuration
└── scripts/                     # Utility shell scripts
```

## 🔐 Security

**Important**: Never commit configuration files with real credentials. The repository includes `.example.yaml` files as templates. Always use `.gitignore` to exclude sensitive configuration files.

## 🧪 Technical Highlights

### Video Processing
- Efficient video clipping using FFmpeg subprocess calls
- Configurable preview duration and start time
- Support for multiple video formats

### API Integration
- RESTful API interactions with proper error handling
- Token-based authentication
- Rate limiting and retry logic
- Async upload status checking

### Workflow Management
- YAML-based configuration for flexibility
- Modular component design
- Comprehensive logging
- State persistence using pickle/YAML

### Code Quality
- Object-oriented design with `VideoObject` class
- Separation of concerns across modules
- Reusable utility functions
- Error handling and validation

## 🤝 Contributing

This is a personal project, but suggestions and improvements are welcome. Please feel free to open an issue or submit a pull request.

## 📝 License

This project is for educational and portfolio purposes.

## 👤 Author

Built for personall client work requiring automation, API integration, and video processing capabilities.

---

**Note**: This project demonstrates technical skills in automation, API integration, and video processing. It is intended for portfolio and educational purposes.

