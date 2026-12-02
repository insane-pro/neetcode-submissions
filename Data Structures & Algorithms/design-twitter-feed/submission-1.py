class Twitter:

    def __init__(self):
        self.timestamp=0
        self.userfollows={}
        self.usertweets={}

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.usertweets:
            self.usertweets[userId]=[]
        self.timestamp+=1
        self.usertweets[userId].append((-self.timestamp,tweetId)) 

    def getNewsFeed(self, userId: int) -> List[int]:
        heap=[]
        if userId  in self.usertweets:
            heap.extend(self.usertweets[userId][-10:])
        if userId in self.userfollows:
            for followeeId in self.userfollows[userId]:
                if followeeId in self.usertweets:
                    heap.extend(self.usertweets[followeeId][-10:])
        heapq.heapify(heap)
        feed=[]
        while heap and len(feed)<10:
             feed.append(heapq.heappop(heap)[1])
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.userfollows:
            self.userfollows[followerId]=set()
        if followeeId!=followerId:
            self.userfollows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.userfollows and (followeeId in self.userfollows[followerId]):
            self.userfollows[followerId].remove(followeeId)
