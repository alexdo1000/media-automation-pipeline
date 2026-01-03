"""
Video processing utilities for generating preview clips.

This module provides functions for cutting video segments and adding overlays
using FFmpeg and MoviePy.
"""

import moviepy.editor as moviepy
import subprocess
import os
import yaml
import sys

config = yaml.safe_load(open("linkvertVentureConfig.yaml"))

def cutVideo(filePath, beginning, duration, outputFileName=''):
    """
    Extract a segment from a video file using FFmpeg.
    
    Args:
        filePath: Path to the input video file
        beginning: Start time in seconds
        duration: Duration of the clip in seconds
        outputFileName: Optional custom output filename
    
    Returns:
        Filename of the generated preview clip
    """
    filename, fileExtension = os.path.splitext(filePath)
    baseFilename = os.path.basename(filePath)

    if outputFileName == '':
        bashCommand = "ffmpeg -ss " + str(beginning) + " -i <inputFile> -t "+ str(duration) +" -c copy <outputFile>"
        splitBashList = bashCommand.split()
        splitBashList[4] = filePath
        splitBashList[9] = "previews/" + baseFilename + "_preview" + fileExtension
        process = subprocess.Popen(splitBashList, stdout=subprocess.PIPE)
        output, error = process.communicate()
        if(error):
            print(error)
            sys.exit(0)
        
        return baseFilename + "_preview" + fileExtension

def addVideoOverlay(videoPath, imagePath, startTime, duration):
    """
    Add an image overlay to a video.
    
    Args:
        videoPath: Path to the video file
        imagePath: Path to the overlay image
        startTime: When to start showing the overlay (seconds)
        duration: How long to show the overlay (seconds)
    """
    video = moviepy.VideoFileClip(videoPath)
    imageOverlay = moviepy.ImageClip(imagePath).set_start(startTime).set_duration(duration).set_pos(("center", "bottom"))
    final = moviepy.CompositeVideoClip([video, imageOverlay])
    final.write_videofile(videoPath)


def main():
    """Example usage of video processing functions."""
    beginningTime = 3
    duration = 7
    # Replace with your video file path
    input_video = "example_video.mp4"
    cutVideoPath = cutVideo(input_video, beginningTime, duration)
    print(f"Preview generated: {cutVideoPath}")
    # Uncomment to add overlay:
    # addVideoOverlay("previews/"+cutVideoPath, "images/overlay.png", 0, 1)

if __name__ == '__main__':
    main()