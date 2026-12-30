# Last updated: 31/12/2026, 10:12:00
# pretty straightforward solution. running two loops
1class Solution:
2    def getConcatenation(self, nums: list[int]) -> list[int]:
3        
4        # ans = array of length 2n
5        # nums = given array of length n
6
7
8        # duplicate the array and add it on the end?
9
10        
11
12        # make empty ans array
13        ans = []
14
15        # run the loop twice
16        for _ in range(2):
17            # loop through nums
18            for num in nums:
19                # add to the ans array
20                ans.append(num)
21        return ans