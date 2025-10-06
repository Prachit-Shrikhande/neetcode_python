# Given two strigs s and t, return true if t is an anagram of s,
# and false otherwise


# Approach 1
def is_anagram(s, t):
    s=list(s)
    t=list(t)
    if len(s)!=len(t):
        return False
    for char in s:
        if char in t:
            t.remove(char)
        else:
            return False
    return True

s = 'som'
t = 'mota'

print(is_anagram(s,t))

