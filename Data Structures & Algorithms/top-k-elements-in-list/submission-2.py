class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freqCount = defaultdict(int)
        ans = [[] for i in range(len(nums)+1)]

        for num in nums:
            freqCount[num]+=1

        for key,value in freqCount.items():
            ans[value].append(key)

        res = []

        for i in range(len(ans)-1, 0, -1):
            for n in ans[i]:
                res.append(n)

                if len(res) == k:
                    return res


        # print(freqCount)


        