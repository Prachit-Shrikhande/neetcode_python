# Product of Array Except Self
# Given an array nums, return  an array answer such that answer[i] is equal to the product of all the elements of 
# nums except nums[i]
# Example 1: Input - nums=[1,2,3,4]
#       Output - [24,12,8,6]


def prod_of_arr(nums:list):
    answer=[]
    for x in nums:
        prod=1
        for y in nums:
            if x is not y:
                prod*=y
        answer.append(prod)
    return answer


print(prod_of_arr([1,2,3,4]))