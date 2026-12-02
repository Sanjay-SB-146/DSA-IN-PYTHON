'''
2. Remove All Negative Numbers from an Array (Extra Question 1)
Problem: Given an integer array, remove all negative numbers in-place. 
Keep only positive numbers and zeroes in their original relative order.
 Return the number of remaining elements.
 '''
def removeNegative(nums):
    k = 0

    for i in range(len(nums)):
        if nums[i] >= 0:
            nums[k] = nums[i]
            k += 1
    return k
nums = [2,5,-2,4,-4,8,9]
k = removeNegative(nums)
print(k)
print(nums[:k])

#TC :- O(n)
#SC :- O(1)