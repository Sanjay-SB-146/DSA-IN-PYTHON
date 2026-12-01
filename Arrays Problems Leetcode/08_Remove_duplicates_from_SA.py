'''
26. Remove Duplicates from Sorted Array
Solved
Easy
Topics
premium lock icon
Companies
Hint
You are given an integer array nums sorted in non-decreasing order. Let k be the number of distinct elements in nums.

Your task is to:

Modify nums in-place so that its first k elements contain each distinct value exactly once, in sorted order.
Return k.
Only the first k elements of nums are checked. The remaining elements can have any value, and you do not need to change the length of the array.

'''
def removeDuplicates(nums):

    i = 0

    for j in range(1, len(nums)):

        if nums[i] != nums[j]:

            i += 1

            nums[i] = nums[j]

    return i + 1
nums = [1,1,2,3,3,4,4,5]
print(removeDuplicates(nums))

#TC :- O(n)
#SC :- 0(1)