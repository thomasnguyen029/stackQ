def reverse_string(nums):
    reversed_nums = []
    for i in nums:
        t=nums.pop()
        reversed_nums.append(t)
    return reversed_nums

print(reverse_string([1,2,3,4,5]))