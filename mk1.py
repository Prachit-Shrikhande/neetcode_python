#Given an integer array n, return true if any value appears at least twice
# in the array, and return false if every element is distinct


# Approach 1
n = [1,4,3,5,4]

unique_list = []

for item in n:
    if item not in unique_list:
        unique_list.append(item)

if len(n) > len(unique_list):
    print(True)
else:
    print(False)

# Approach 2 (Better)

def detect_duplicate(n: list):
    u = []
    for item in n:
        if item in u:
            return True
        else:
            u.append(item)
    return False

print(detect_duplicate([1,4,3,5]))



