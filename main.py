import linkvertisationBot
import redgifUploader
import videoPreviewGenerator
import cyberdropLinkParser
import subprocess
from datetime import datetime
import praw
import os
import sys
import yaml
import pickle
import time

config = yaml.safe_load(open("linkvertVentureConfig.yaml"))
PICKLE_PATH = "pickle"
os.makedirs(PICKLE_PATH, exist_ok=True)

def latestSubdir(b='.'):
    """
    Find the most recently modified subdirectory.
    
    Args:
        b: Base directory to search (default: current directory)
    
    Returns:
        Path to the most recently modified subdirectory
    """
    result = []
    for d in os.listdir(b):
        bd = os.path.join(b, d)
        if os.path.isdir(bd): 
            result.append(bd)
    if not result:
        raise ValueError(f"No subdirectories found in {b}")
    latest_subdir = max(result, key=os.path.getmtime)
    print(f"Latest subdirectory: {latest_subdir}")
    return latest_subdir

def saveVarIntoFile(filepath, varToSave):
    """
    Save a variable to a YAML file.
    
    Args:
        filepath: Path to save file (without extension)
        varToSave: Variable to serialize to YAML
    """
    with open(filepath + ".yml", 'w') as outfile:
        yaml.dump(varToSave, outfile)

"""
Main orchestration script for the video processing pipeline.

Workflow:
1. Download media files using Cyberdrop-DL
2. Parse download logs to extract video information
3. Generate monetized links for each video
4. Create preview clips from full videos
5. Upload previews to RedGifs
6. Optionally post to Reddit (commented out by default)
"""

# Step 1: Prepare URLs.txt file with media album URLs

# Step 2: Download media files and create log file
BEGIN_RUN_TIME = str(datetime.now()).replace(" ", "")
os.makedirs("logs", exist_ok=True)
cyberdropLogFilename = "logs/log_" + BEGIN_RUN_TIME + ".txt"
with open(cyberdropLogFilename, "a") as f:
    pass  # Create empty log file

bashCommand = "cyberdrop-dl --exclude-images --exclude-audio --log-file {}".format(cyberdropLogFilename)
process = subprocess.Popen(bashCommand.split(), stdout=subprocess.PIPE)
output, error = process.communicate()
print(output.decode() if output else "")
print(error.decode() if error else "")
print("Media download completed")

# Step 3: Parse download log to extract video links and filenames
videoObjectsList = cyberdropLinkParser.parseLogFileIntoLinks(cyberdropLogFilename)

# Steps 4-6: Process each video object
for videoObject in videoObjectsList:
    # Step 4: Generate monetized link for video
    videoObject.linkvertiseLink = linkvertisationBot.linkvertiseLink(videoObject.link)
    videoObject.linkvertiseLinkSplit = linkvertisationBot.splitUrl(videoObject.linkvertiseLink)

    # Step 5: Generate video preview
    latestNestedDownloadFolder = latestSubdir("./Downloads")
    videoObjectFilepath = "{}/{}".format(latestNestedDownloadFolder, videoObject.filepath)
    videoObject.previewVideoFilename = videoPreviewGenerator.cutVideo(
        videoObjectFilepath, 
        config['videoPreview']['beginningTime'], 
        config['videoPreview']['duration']
    )

    # Step 6: Upload preview to RedGifs
    tempToken = config['redGif']['token']
    videoObject.gifUrl = redgifUploader.uploadFile(
        "previews/{}".format(videoObject.previewVideoFilename), 
        tempToken
    )

    # Initialize metadata structure for manual editing
    videoObject.redditInfo = {
        "postTitle": "post_title_here",
        "subreddits": "subreddits_here",
        "commentText": "comment_text_here",
    }

    # Rate limiting between uploads
    time.sleep(config['redGif']['uploadInterval'])

    # Step 7: Reddit posting (disabled by default)
    # Uncomment and configure to enable automated Reddit posting
    # reddit = praw.Reddit(
    #     client_id=config['reddit']['users'][0]['clientId'],
    #     client_secret=config['reddit']['users'][0]['clientSecret'],
    #     password=config['reddit']['users'][0]['password'],
    #     user_agent=config['reddit']['users'][0]['userAgent'],
    #     username=config['reddit']['users'][0]['username'],
    # )
    # postId = reddit.subreddit(config['reddit']['sub']).submit(
    #     videoObject.redditInfo['postTitle'], 
    #     url=videoObject.gifUrl
    # )
    # submission = reddit.submission(postId)
    # submission.mod.approve()
    # submission.reply("[Full video link]({})".format(videoObject.linkvertiseLink))

# Save processed video objects to YAML file
output_file = os.path.join(PICKLE_PATH, f"{config['outputYmlName']}_{BEGIN_RUN_TIME}")
saveVarIntoFile(output_file, videoObjectsList)
print("Pipeline execution completed successfully")
print(f"Output saved to: {output_file}.yml")