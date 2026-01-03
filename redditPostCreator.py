"""
Reddit automation for posting content and managing submissions.

This module handles Reddit API interactions including posting, commenting,
crossposting, and moderation actions.
"""

import yaml
import pickle
import praw
import sys
import time
import sleepMessage

config = yaml.safe_load(open("linkvertVentureConfig.yaml"))
videoObjectsList = yaml.load(open("pickle/{}".format(config['reddit']['pickleFile'])), Loader=yaml.Loader)

for videoObject in videoObjectsList:
    # Step 7
    # Upload to reddit
    reddit = praw.Reddit(
        client_id=config['reddit']['users'][0]['clientId'],
        client_secret=config['reddit']['users'][0]['clientSecret'],
        password=config['reddit']['users'][0]['password'],
        user_agent=config['reddit']['users'][0]['userAgent'],
        username=config['reddit']['users'][0]['username'],
    )
    postId = reddit.subreddit(config['reddit']['sub']).submit("{} | full vid in desc".format(videoObject.redditInfo['postTitle']), url=videoObject.gifUrl)
    submission = reddit.submission(postId)
    # Approve it and reply with linkvertise link
    print(submission.title)
    submission.mod.approve()
    # submission.reply("[Full video link (linkvertise)]({})".format(videoObject.linkvertiseLink))
    # submission.reply("Full video link below, remove spaces\n\n{}".format(videoObject.linkvertiseLinkSplit))
    # repliesArr = ["Full video link in other comment, remove the 2 spaces", videoObject.linkvertiseLinkSplit]
    repliesArr = ["Full video link below, remove spaces\n\n{}".format(videoObject.linkvertiseLinkSplit)]
    
    print("Waiting {} seconds (reply interval)".format(config['reddit']['replyInterval']))
    time.sleep(config['reddit']['replyInterval'])
    submission.reply(repliesArr[0])
    # print("Waiting {} seconds (reply interval)".format(config['reddit']['replyInterval']))
    # time.sleep(config['reddit']['replyInterval'])
    # submission.reply(repliesArr[1])
    
    # submission.reply(videoObject.linkvertiseLinkSplit)

    # Get submission again after comments
    submission = reddit.submission(postId)
    timeWaitingForCommentsToAppear = 0
    COMMENT_TIMEOUT = 30
    WAIT_FOR_COMMENT_INTERVAL = 4.1
    while len(submission.comments) < len(repliesArr) and timeWaitingForCommentsToAppear < COMMENT_TIMEOUT:
        print("Waiting {} seconds to refresh comments to approve".format(WAIT_FOR_COMMENT_INTERVAL))
        time.sleep(WAIT_FOR_COMMENT_INTERVAL)
        timeWaitingForCommentsToAppear += WAIT_FOR_COMMENT_INTERVAL
        submission = reddit.submission(postId)
        print("Approved all comments")
    if len(submission.comments) < len(repliesArr):
        print("Couldn't approve all comments")

    for top_level_comment in submission.comments:
        top_level_comment.mod.approve()

    # Try to approve one more time before before crosspost in case it wasn't approve
    SLEEP_BEFORE_CROSSPOST = 54
    sleepMessage.sleepMessage("Sleeping for {} seconds while waiting to approve message".format(SLEEP_BEFORE_CROSSPOST), SLEEP_BEFORE_CROSSPOST)

    # Crossposting functionaltiy
    for crosspostSubreddit in config['reddit']['crosspostSubreddits']:
        try:
            reddit.subreddit(crosspostSubreddit).subscribe()
        except:
            print("Exception while trying to join /r/{}".format(crosspostSubreddit))

        print("Sleeping for {} seconds between crossposts".format(config['reddit']['crossPostInterval']))
        time.sleep(config['reddit']['crossPostInterval'])

        title=videoObject.redditInfo['postTitle']
        if crosspostSubreddit == 'NSFWasianbabygirls':
            title += " abg"
        if crosspostSubreddit == 'AsianInvasion':
            # add code here to add flair 
            pass

        submission.crosspost(crosspostSubreddit, title=title, send_replies=True)
        print("Posted to {}".format(crosspostSubreddit))
    
    print("Sleeping for {} seconds".format(config['reddit']['postInterval']))
    time.sleep(config['reddit']['postInterval'])
