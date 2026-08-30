nums = [2, 7, 11, 45]
target = 9 
def brute_force_real(nums, target):
    seen={}
    for i,num in enumerate(nums):
        print (i , num)

        #now get the target
        compliment = target - num 
        if compliment in seen:
            return [seen[compliment], i]
    # if NO then remember this numebr in the seen    
        seen[num] = i 

    return []

print (brute_force_real(nums, target))
        

        

    