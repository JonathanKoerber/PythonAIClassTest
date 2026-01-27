from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""
  


# test casesif
if __name__ == "__main__":
    solution = Solution()
    print(solution.longestCommonPrefix(["flower","flow","flight"]))  # Output: "fl"
    print(solution.longestCommonPrefix(["dog","racecar","car"]))     # Output