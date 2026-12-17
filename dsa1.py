# # numbers = [12, 5, 8, 20, 15]
# # target = 99

# # for num in numbers:
# #     if num == target:
# #         print(f"Found {num } at",numbers.index(num))
# #         break
    
# # else:
# #     print("target is not on the list")


# # numbers = [14, 7, 23, 9, 31, 18]
# # target = 31

# # for index,value in enumerate(numbers):
# #     if value == target:
# #         print(value,"found at",index)
# #         break
# # else:
# #     print("target not found")     


# # numbers = [3, 8, 12, 17, 23, 29, 35, 41, 50]
# # target = 35

# # low=0
# # high=(len(numbers)) -1


# # while low <= high:
# #     mid = (low+high)//2
# #     if numbers[mid] == target:
# #         print(numbers[mid],"found at",mid)
# #         break
# #     elif numbers[mid] < target:
# #         low = mid + 1
# #     else:
# #         high = mid-1
# # else:
# #     print("target not found!")


# # numbers = [2, 7, 11, 15]
# # target = 9

# # for i in range(len(numbers)):
# #     for j in range(i+1 , len(numbers)):
# #         if i!=j:
# #             if numbers[i] + numbers[j] == target:
# #                 print(i,j)




# # numbers = [2, 7, 11, 15]
# # target = 9
# # seen = {}

# # for i,num in enumerate(numbers):
# #     complement = target-num
# #     if complement in seen:
# #         print([seen[complement],i])
# #     seen[num] = i

# # def containsDuplicated():
# #     nums = [4, 7, 9, 7]
# #     seen=set()

# #     for num in nums:
# #         if num in seen:
# #             return True
# #         else:
# #             seen.add(num)
# #     return False


# # def main():
# #     s= "friend"
# #     t= "rednif"
# #     print(isAnagram(s,t))

# # def isAnagram(s,t):

# #     if len(s) != len(t):
# #         return False
    
# #     count_s ={}
# #     count_t ={}

# #     for char in s:
# #         if char in count_s:
# #             count_s[char] += 1
# #         else:
# #             count_s[char] = 1

# #     for char in t:
# #         if char in count_t:
# #             count_t[char] += 1
# #         else:
# #             count_t[char] = 1

# #     return count_s == count_t
# # main()     

# # def main():
# #     strs = ["eat", "tea", "tan", "te"]
# #     groups={}
# #     print(anagram(strs,groups))
# # def anagram(strs,groups):
# #     for word in strs:
# #         grp={}
# #         for char in word:
# #             if char in grp:
# #                 grp[char] +=1
# #             else:
# #                 grp[char]=1
# #         groups[word]=grp
# #     return groups
# # main()

# def main():
#     s = "hello"
#     t = "lelho"
#     print(anagram(t,s))
# def anagram(t,s):
#     if len(s)!=len(t):
#         return False

#     dict_s ={}
#     dict_t ={}
    
#     for letter in s:
#         if letter in dict_s:
#             dict_s[letter] += 1
#         else:
#             dict_s[letter]=1
        
#     for letter in t:
#         if letter in dict_t:
#             dict_t[letter] += 1
#         else:
#             dict_t[letter]=1

#     return dict_s == dict_t
# main()
# def main():
#     print(sequence())
# def sequence():
#     nums=[6,7,8,9,34,54,55,56,57,58,59,678,567,4325,6,56577,868]
#     set_nums= set(nums)
#     longest=0

#     for num in set_nums:
#         if num -1 not in set_nums:
#             current_num = num
#             current_count = 1
#         while current_num +1 in set_nums:
#             current_count +=1
#             current_num +=1
#         longest=max(longest,current_count)
#     return longest
# main()

# def main():
#     numbers = [4, 7, 2, 7, 9, 4, 1]
#     nums=set(numbers)
#     print(nums)
#     print(7 in nums)
#     data={}
#     count=0
#     for num in numbers:
#         if num in data:
#             num +=1
#         else:
#             data[num]=1
#             count+=1
#     print(count)
# main()

ip_logs = [
    "192.168.1.1",
    "10.0.0.1",
    "192.168.1.1",
    "172.16.0.1",
    "10.0.0.1",
    "8.8.8.8"
]

unique_ips=set()

for ip in ip_logs:
    if ip in unique_ips:
        print("Duplicate IP found",ip)
    else:
        unique_ips.add(ip)
print(unique_ips)