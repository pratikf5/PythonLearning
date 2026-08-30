nums = [1,2,3,4]
#we use for loop to loop it down 
for i  in range (len(nums)):
    print (i , nums[i])

#if we use enumerate
for i, num in enumerate (nums):
    print(i , num)