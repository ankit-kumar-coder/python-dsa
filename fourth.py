numbers = [10, 20, 30, 40]
for i in range(len(numbers)):
    print(i, numbers[i])
numbers = [10, 25, 5, 80, 45]

largest = numbers[0]

for num in numbers:
    if num < largest:
        largest = num

print(largest)
def reverse_arr_in_place(arr):
    left=0
    right=len(arr)-1
    while left<right:
        arr[left], arr[right]=arr[right], arr[left]
        left+=1
        right-=1
    return arr
print(reverse_arr_in_place([1,2,3,4,5]))


def is_palindrome(arr):
    left=0
    right=len(arr)-1
    while left<right:
        if arr[left]!=arr[right]:
            return False
        left+=1
        right-=1
    return True
print(is_palindrome([1,2,3,2,1]))

def is_palindrome_string(s):
    left=0
    right=len(s)-1
    while left<right:
        if s[left]!=s[right]:
            return False
        left+=1
        right-=1
    return True
print(is_palindrome_string("racecar"))

def two_sum(arr,target):
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]+arr[j]==target:
                return [i,j]
    return []
print(two_sum([2,7,11,15],9))


def two_sum_optimized(arr,target):
    num_map={}
    for i,num in enumerate(arr):
        complement=target-num
        if complement in num_map:
            return [num_map[complement],i]
        num_map[num]=i
    return []
print(two_sum_optimized([2,7,11,15],9))