# Given an array of integers nums and an integer target, 
# return indices of two numbers such that they add up to target.
# You may assume that each imput would have exactly one solution, and you may not use the same element twice.
# You can return the answer in any order


def two_sum(nums: list, target:int):
    sol=[]
    for i in range(len(nums)):
        for j in range(len(nums)):
            if i!=j and len(sol)<=2:
                if nums[i]+nums[j]==target:
                    sol.append(i)
                    sol.append(j)
                    return sol
    return sol

print(two_sum([15,7,3,11], 26))