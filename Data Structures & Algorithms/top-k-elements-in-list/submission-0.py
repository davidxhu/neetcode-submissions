class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        output = []

        for num in nums: 
            if num in counter:
                counter[num] += 1
            else:
                counter[num] = 1

        for i in range(k):
            most_freq = max(counter, key=counter.get)
            output.append(most_freq)
            del counter[most_freq]

        return output