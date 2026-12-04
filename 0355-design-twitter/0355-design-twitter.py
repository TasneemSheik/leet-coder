

from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []

        users = self.following[userId] | {userId}

        for user in users:
            if self.tweets[user]:
                time, tweetId = self.tweets[user][-1]
                heapq.heappush(heap, (-time, tweetId, user,
                                      len(self.tweets[user]) - 1))

        result = []

        while heap and len(result) < 10:
            time, tweetId, user, index = heapq.heappop(heap)
            result.append(tweetId)

            if index > 0:
                new_time, new_tweet = self.tweets[user][index - 1]

                heapq.heappush(
                    heap,
                    (-new_time, new_tweet, user, index - 1)
                )

        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
