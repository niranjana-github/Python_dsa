class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d={}
        for word in strs:
            count=[0]*26
            for i in word:
                index=ord(i)-ord('a')
                count[index]+=1
            key=tuple(count)
            if key not in d:
                d[key]=[word]
            else:
                d[key].append(word)
        return list(d.values())
