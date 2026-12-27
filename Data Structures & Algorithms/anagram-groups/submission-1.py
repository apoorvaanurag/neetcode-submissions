class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        strMap = defaultdict(list)

        for word in strs:
            arr = [0]*26
            for letter in word:
                arr[ord(letter)-ord('a')]+=1
            
            strMap[tuple(arr)].append(word)

        ans = []
        for val in strMap.values():
            ans.append(val)

        return ans

        