# Top K frequent elements
# Given an integer array nums and integer k, retrurn the k most frequent elements
# Example1 IP - nums = [1,1,1,2,2,3], k=2
#        OP - [1,2]
# Example2 IP - nums = [1], k=1
#          OP - [1]

def frequent_elements(nums: list, k:int):
    nums_set = set(nums)
    nums_freq = []
    for n in nums_set:
        nums_freq.append([n,nums.count(n)])
    nums_freq.sort(key=lambda x:x[1], reverse=True)
    result=[]
    for i in range(k):
        result.append(nums_freq[i][0])
    return result
            
        
l = [1,1,1,2,2,3]

print(frequent_elements(l,2))