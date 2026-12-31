# Last updated: 31/12/2026, 12:04:16
1class Solution:
2    def shuffle(self, nums: List[int], n: int) -> List[int]:
3        
4
5        # split the arary into two
6        # then spread them into a new array
7
8        # make new array
9
10        ans = []
11
12        # get the middle of the array
13        # mid = len(nums)//2
14        # n is the middle anyway...
15
16
17        # split the array into two
18        x_arr = nums[:n]
19        y_arr = nums[n:]
20
21        # add them to the final array
22        
23        # there are n numbers each for x and y, so this adds 2n numbers
24        for num in range(n):
25            ans.append(x_arr[num])
26            ans.append(y_arr[num])
27        return ans