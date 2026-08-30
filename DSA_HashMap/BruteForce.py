#create a phone book 
# phone_book = {}
# phone_book["Pratik"] = 9876543
# phone_book["Arpita"] = 9867667

# print(phone_book)

# if "Pratik" in phone_book:
#     print("Found")

# nums = [2,7,11,15]
# print (len(nums))  
#  #target = 9 
# target = 9
# def brute_force_define(nums, target ):
    
#     for i in range(len(nums)):
#         for j in range(i+1 , len(nums)):
#             if(nums[i] + nums[j]) == target:
#                 return [i, j]

# print (brute_force_define(nums,target ))

#Lets practice 
nums = [2, 7, 11, 16]
target = 9 
def brute_force_define(nums, target):
    for i in range (len(nums)):
        print(i , nums[i])
        for j in range (i + 1 , len(nums)):
            print (j, nums[j])
            if(nums[i] + nums[j ] == target):
                return[i, j]
print (brute_force_define(nums,target ))

