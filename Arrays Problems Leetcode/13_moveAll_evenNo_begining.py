'''
3. Move All Even Numbers to the Beginning (Extra Question 2)
Problem: Given an integer array, move all even numbers to the beginning of the 
array while maintaining their relative order. 
Move all odd numbers to the end. 
Perform the operation in-place and return the number of even elements.
'''
def moveBegin(nums):
    k = 0
    odd = []

    for i in range(len(nums)):
        if nums[i] % 2 == 0:
            nums[k] = nums[i]
            k += 1
        if nums[i] % 2 != 0:
            odd.append(nums[i])

    nums[k:] = odd
    return k
nums = [1,2,3,4,5,6,7,8]
k = moveBegin(nums)
print(k)
print(nums)

#TC :- O(n)
#SC :- O(n)