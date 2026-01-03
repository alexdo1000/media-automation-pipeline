"""
Parse Cyberdrop-DL log files to extract video links and filenames.

This module processes download logs to identify media files and convert
media URLs to stream URLs for further processing.
"""

class VideoObject:
    """
    Represents a video object with its link and filepath.
    
    Attributes:
        link: URL to the video stream
        filepath: Local filepath of the video
    """
    def __init__(self, link, filepath):
        self.link = link
        self.filepath = filepath


def parseLogFileIntoLinks(filepath):
    """
    Parse a Cyberdrop-DL log file to extract video links and convert them to stream URLs.
    
    Args:
        filepath: Path to the log file to parse
    
    Returns:
        List of VideoObject instances
    """
    with open(filepath, 'r') as file:
        fileStr = file.read().rstrip()
    links = []
    videoObjectsList = []

    searchStr = "315:Working on "
    beginningOfLinkIndex = fileStr.find(searchStr)
    while(beginningOfLinkIndex != -1):
        
        beginningOfLinkIndex += len(searchStr)
        fileStr = fileStr[beginningOfLinkIndex:]
        endOfLinkIndex = fileStr.find("\n")
        if(endOfLinkIndex == -1):
            link = fileStr
        else:
            link = fileStr[:endOfLinkIndex]


        # Change media strings to stream strings
        httpsSubStr = "https://"
        bunkrSubStr = ".bunkr.ru/"
        beginningSubStrToReplace = link.find(httpsSubStr) + len(httpsSubStr)
        endSubStrToReplace = link.find(bunkrSubStr)
        # Append v/

        videoFilepath = link[endSubStrToReplace + len(bunkrSubStr):]
        videoFilepath = videoFilepath.replace("edia-files12.bunkr.la/", "")
        print(videoFilepath)
        
        link = link[:endSubStrToReplace + len(bunkrSubStr)] + "v/" + link[endSubStrToReplace + len(bunkrSubStr):]

        # Add stream word to beginning
        strToReplace = link[beginningSubStrToReplace:endSubStrToReplace]
        link = link.replace(strToReplace, "stream")

        currVideoObj = VideoObject(link, videoFilepath)
        videoObjectsList.append(currVideoObj)
        # links.append(link)
        beginningOfLinkIndex = fileStr.find(searchStr)

    return videoObjectsList
        
def main():
    videoObjectsList = parseLogFileIntoLinks("log.txt")
    for videoObj in videoObjectsList:
        print(videoObj.filepath)
        print(videoObj.link)
        print()

if __name__ == '__main__':
    main()