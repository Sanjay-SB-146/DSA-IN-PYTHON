def removeElement(nums, val):

    i = 0

    for j in range(len(nums)):

        if nums[j] != val:

            nums[i] = nums[j]
            i += 1

    return i


nums = [3, 2, 2, 3, 4, 2]
val = 2

k = removeElement(nums, val)

print("Count:", k)
print("Array:", nums[:k])
