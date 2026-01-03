"""
RedGifs API integration for uploading and managing video content.

This module handles the complete upload workflow including ticket creation,
file upload, status checking, and final submission.
"""

import requests
import hashlib
import os
import time
import sys
from urllib.parse import urlparse
import yaml

config = yaml.safe_load(open("linkvertVentureConfig.yaml"))

UPLOAD_TICKET_ENDPOINT = "https://api.redgifs.com/v2/upload"

def generateTempToken():
    """
    Generate a temporary authentication token from RedGifs API.
    
    Returns:
        Temporary token string
    """
    tempTokenEndpoint = "http://api.redgifs.com/v2/auth/temporary"
    resp = requests.get(url = tempTokenEndpoint)
    data = resp.json()
    tempToken = data['token']
    return tempToken

def md5(fname):
    """
    Calculate MD5 hash of a file.
    
    Args:
        fname: Path to the file
    
    Returns:
        MD5 hash as hexadecimal string
    """
    hash_md5 = hashlib.md5()
    with open(fname, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()

def uploadFile(filepath, token):
    """
    Upload a video file to RedGifs and return the public URL.
    
    Args:
        filepath: Path to the video file to upload
        token: RedGifs authentication token
    
    Returns:
        Public URL to the uploaded content
    """
    token = token = config['redGif']['token']

    data = requestUploadTicket(token)
    print(data)

    # Check if file was uploaded before
    if 'method' in data and data['method'] == 'PUT':
        # File was not found on server, need to upload
        uploadUrlEndpoint = data['url']
        print("Uploading")

        filename, fileExtension = os.path.splitext(filepath)
        headers = {}
        # if(fileExtension == 'mp4'):
        headers['Content-type'] = 'video/mp4'
        resp = requests.put(url = uploadUrlEndpoint, data=open(filepath, 'rb'), headers=headers)

        
        if(resp.status_code == 200):
            print("Good")

            uploadTicketId = urlparse(uploadUrlEndpoint).path.rsplit('/', 1)[-1]
            if checkTicketStatus(token, uploadTicketId) == 'ready':
                # Ticket is ready now, time to submit the gif
                data = submitGif(token, uploadTicketId)
                gifUrl = "https://www.redgifs.com/watch/" + data['id']
                return gifUrl
            
            else:
                print("ticket failed...")



        else:
            print("Bad")
        
            
        # data = resp.json()
        # print(data)

    else:
        # File was found on server, no need to reupload
        print("File found on server")
        pass

    # print(data)

def requestUploadTicket(token):
    """
    Request an upload ticket from RedGifs API.
    
    Args:
        token: RedGifs authentication token
    
    Returns:
        JSON response containing upload ticket information
    """
    reqHeaders = {'Authorization': 'Bearer {}'.format(token), 'Content-Type': 'application/json'}
    jsonData = {}  # Can include MD5 hash for duplicate detection
    
    resp = requests.post(url=UPLOAD_TICKET_ENDPOINT, headers=reqHeaders, json=jsonData)
    return resp.json()
    
def checkTicketStatus(token, uploadTicketId):
    """
    Poll the upload ticket status until it's ready or failed.
    
    Args:
        token: RedGifs authentication token
        uploadTicketId: ID of the upload ticket to check
    
    Returns:
        Status string ('ready' or 'failed')
    """
    # reqHeaders = {'Authorization': 'Bearer {}'.format(token), 'Content-Type': 'application/json'}
    url = UPLOAD_TICKET_ENDPOINT + "/" + uploadTicketId + "/status"
    ticketReady = False
    waitInterval = 3
    

    while(ticketReady == False):
        resp = requests.get(url = url)
        data = resp.json()
        status = data['status']

        if status == 'ready':
            ticketReady = True
            break
        elif status == 'failed':
            print("Ticket failed... Error below")
            print(data['error'])
            sys.exit(0)

        print("Checking ticket status still... Waiting {} seconds".format(waitInterval))
        time.sleep(waitInterval)
    return "ready"

def submitGif(token, uploadTicketId):
    """
    Submit the uploaded file to RedGifs for processing.
    
    Args:
        token: RedGifs authentication token
        uploadTicketId: ID of the completed upload ticket
    
    Returns:
        Dictionary containing gif metadata including ID and duration
    """
    GIF_SUBMIT_ENDPOINT = "https://api.redgifs.com/v2/gifs/submit"
    reqHeaders = {'Authorization': 'Bearer {}'.format(token), 'Content-Type': 'application/json'}
    jsonData = {
        "ticket": uploadTicketId,
        "keepAudio": "true",
        "private": "false",
        "tags": config['redGif']['tags']
    }

    resp = requests.post(url = GIF_SUBMIT_ENDPOINT, headers=reqHeaders, json=jsonData)

    if resp.status_code == 200:
        data = resp.json()
        gifId = data['id']
        processingDuration = data['duration']

        print("Processing gif... Waiting {} seconds".format(processingDuration))
        time.sleep(processingDuration)

        print("Checking gif status now")
        gifStatusData = checkGifStatus(token, gifId)
        print(gifStatusData)
        return gifStatusData
    else:
        print("Failed response from submitting gif")
        print(resp.json())
        sys.exit(0)
        return

def checkGifStatus(token, gifId):
    """
    Check the processing status of a submitted gif.
    
    Args:
        token: RedGifs authentication token
        gifId: ID of the gif to check
    
    Returns:
        Dictionary containing gif status and metadata
    """
    reqHeaders = {'Authorization': 'Bearer {}'.format(token), 'Content-Type': 'application/json'}
    gifStatusEndpoint = "https://api.redgifs.com/v1/gifs/fetch/status/{}".format(gifId)
    gifReady = False
    data = {}

    while(gifReady == False):
        resp = requests.get(url = gifStatusEndpoint, headers=reqHeaders)
        data = resp.json()
        waitInterval = 2
        # print(data)
        
        if data['task'] == 'complete':
            gifReady = True
        elif data['task'] == 'error':
            print("Encountered gif status error")
            print(data)
            sys.exit(0)
        
        print("Gif still processing... Waiting {} seconds to check again".format(waitInterval))
    print("Gif processing complete.")
    return data
    





    


    





def main():
    """Example usage of RedGifs upload functions."""
    tempToken = generateTempToken()
    # Replace with your video file path
    video_file = "previews/example_video_preview.mp4"
    gifUrl = uploadFile(video_file, tempToken)
    print(f"Uploaded to: {gifUrl}")

if __name__ == '__main__':
    main()