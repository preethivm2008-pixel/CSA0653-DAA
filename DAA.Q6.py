def find_max_sorted(nums):
    if not nums:
        return "List is empty"
    nums.sort()      
    return nums[-1]  
print(find_max_sorted([]))                 
print(find_max_sorted([5]))                
print(find_max_sorted([3, 3, 3, 3, 3]))   
