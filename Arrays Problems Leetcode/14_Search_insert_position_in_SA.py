'''
35. Search Insert Position
Easy
Topics
premium lock icon
Companies
Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

You must write an algorithm with O(log n) runtime complexity.

 

Example 1:

Input: nums = [1,3,5,6], target = 5
Output: 2
Example 2:

Input: nums = [1,3,5,6], target = 2
Output: 1
Example 3:

Input: nums = [1,3,5,6], target = 7
Output: 4
 

Constraints:

1 <= nums.length <= 104
-104 <= nums[i] <= 104
nums contains distinct values sorted in ascending order.
-104 <= target <= 104
'''
def searchInsert(nums,target):
    low = 0
    high = len(nums)-1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return low #It will return correct insertion position if element not in array
nums = [1,3,4,5,6]
target = 7
print(searchInsert(nums,target))

#TC :- O(log n)
#SC :- O(1)

# Extra Questions
'''
2. Find the First Occurrence of a Number (Extra Question 1 – Not LeetCode)
Problem: Given a sorted array that may contain duplicate elements, 
find the first occurrence of a target number. Return its index. 
If the target is not present, return -1.
'''

def firstOccurrence(nums, target):
    low = 0
    high = len(nums) - 1
    ans = -1

    while low <= high:
        mid = (low + high) // 2

        if nums[mid] == target:
            ans = mid
            high = mid - 1

        elif nums[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return ans


nums = [1, 2, 2, 2, 3, 4, 5]
target = 6

ans = firstOccurrence(nums, target)
print(ans)

#TC :- O(log n)
#SC :- O(1)

'''
3. Find the Floor of a Number in a Sorted Array (Extra Question 2 – Not LeetCode)
Problem: Given a sorted array and a target number, 
find the greatest element that is smaller than or equal to the target.
 Return its index. 
If no such element exists, return -1.
'''
def floorNumber(nums,target):
    low = 0
    high = len(nums) - 1
    ans = -1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] <= target:
            ans = mid
            low = mid + 1
        else:
            high = mid - 1
    return ans
nums = [1,3,5,7,9]
target = 0
print(floorNumber(nums,target))
