class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #separate nums into a hashmap, where the key is the actual number and the value is the amount of times the number shows up in nums
        #then, return the k most frequent elements by taking the highest values of the hashmap and outputting the keys in the form of a list
        hashmap = defaultdict(int)

        for n in nums:
            hashmap[n] += 1

        return sorted(hashmap, key=hashmap.get, reverse=True)[:k]


        