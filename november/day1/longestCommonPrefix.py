class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        first = strs[0]
        prefix = ""

        for i in range(len(first)):
            for word in strs:
                if i >= len(word) or first[i] != word[i]:
                    return prefix

            prefix += first[i]

        return prefix
