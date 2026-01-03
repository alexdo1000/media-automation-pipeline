import base64
from urllib.parse import urlparse
import random

def linkvertiseLink(base_href, user_id=554105):
    """
    Generate a Linkvertise monetized link from a base URL.
    
    Args:
        base_href: The original URL to monetize
        user_id: Linkvertise user ID (default: 554105)
    
    Returns:
        A Linkvertise monetized URL
    """
    user_id = str(user_id)

    base_url = "https://link-to.net/" + user_id + "/" + str(random.random() * float(1000)) + "/dynamic/"

    dataBytes = base_href.encode("utf-8")

    href = base_url + "?r=" + base64.b64encode(dataBytes).decode("utf-8") 
    print(href)
    return href

def splitUrl(url):
    """
    Split a URL to avoid spam filters by inserting spaces.
    
    Args:
        url: URL to split
    
    Returns:
        URL string with spaces inserted
    """
    parts = urlparse(url)
    splitUrl = parts.netloc[:parts.netloc.find(".")] + " " + ". " + parts.netloc[parts.netloc.find(".")+1:] + parts.path + "?" + parts.query
    return splitUrl

def main():
    """Example usage of link monetization functions."""
    base_href = "https://example.com/video.mp4"
    linkvertiseHref = linkvertiseLink(base_href)
    print(f"Monetized link: {linkvertiseHref}")
    print(f"Split URL: {splitUrl(linkvertiseHref)}")

if __name__ == '__main__':
    main()