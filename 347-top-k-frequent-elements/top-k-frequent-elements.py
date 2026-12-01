class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # return k most frequent items 

        # add all items to a dictionary, default - O(n)
        # we sort the dictionary into a list upto a certain point and return that - O()

        numCount = defaultdict(int)

        for num in nums:
            numCount[num] += 1
        
        # 1: 3, 2: 2, 3: 1

        desc = sorted(numCount, key= numCount.get, reverse=True)

        return desc[0:k]



        
