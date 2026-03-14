num=[2,7,9,3,8,10]
Target=9
def two_num_sum(nums, target):
    left=0
    right=len(nums)-1

    while left<right:
        current_num= nums[left]+nums[right]

        if current_num==target:
            return[left, right]
        
        elif current_num<target:
            left=left+1

        else:
            right -= 1
            return None
    print("numbers to get target sum agr:",)
    print(two_num_sum(num , Target))
    print(target)



