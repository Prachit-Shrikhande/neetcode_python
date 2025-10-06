# Group anagrams
# Given an array of strings strs, group the anagrams together. You can return the answer in any order.
# Example input: strs= ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']
#       output: [['bat'], ['nat', 'tan'], ['ate', 'eat', 'tea']] 


from collections import Counter


def check_anagram(s,t):
    s=list(s)
    t=list(t)
    if Counter(s)==Counter(t):
        return True
    return False


def group_anagrams(strs:list):
    result = []
    while strs:
        groups = []
        c = strs.pop(0)
        groups.append(c)
        for item in strs:
            if check_anagram(c, item):
                groups.append(item)
                strs.remove(item)
        result.append(groups)
    return result

print(group_anagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']))
