import praw

class RedditPostCreator:
    def __init__(self, client_id, client_secret, password, user_agent, username):
        self.reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            password=password,
            user_agent=user_agent,
            username=username,
        )

    def testConnection(self):
        for submission in self.reddit.subreddit("test").hot(limit=10):
            print(submission.title)
            


def main():
    """
    Example usage of RedditPostCreator class.
    Replace with your own credentials from config file.
    """
    # Load credentials from config
    import yaml
    config = yaml.safe_load(open("../linkvertVentureConfig.yaml"))
    user_config = config['reddit']['users'][0]
    
    redditPostCreatorObj = RedditPostCreator(
        user_config['clientId'],
        user_config['clientSecret'],
        user_config['password'],
        user_config['userAgent'],
        user_config['username']
    )
    print(f"Reddit connection status: {redditPostCreatorObj.reddit.read_only}")



if __name__ == '__main__':
    main()