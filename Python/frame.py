# print("hello")
# import string
# # def frame(w1,w2) :
# #    for word in w1:
# #       if  word in w2:
# #          w1.remove(word)
# #          w2.remove(word)
# #    print (f"wi{w1},{w2}")       
# # frame("yash","riya")

# def remove_matching_word(l1,l2):
#     for i in range(len(l1)):
#         for j in range(len(l2)):
#             if l1[i]==l2[j]:
#                 c=l1[i]
#                 l1.remove(c)
#                 l2.remove(c)
#                 l =l1+["*"]+l2
#                 return [l,True]
#     l =l1+["*"]+l2        
#     return [l , False]
   



# p1 =input("enter the name")
# p1=p1.lower()
# p1=p1.replace(" ","")


# p2 =input("enter the name")
# p2=p2.lower()
# p2=p2.replace(" ","")

# l1 =list(p1)
# l2 =list(p2)
# processed=True
# while processed:
#   ret_list=remove_matching_word(l1,l2)
#   con_list=ret_list[0]
#   processed=con_list[1]
#   star_index= con_list.index("*")
#   l1=con_list[:star_index]
#   l2=con_list[star_index+1:]

# count=len(l1)+len(l2)
# result=["friends","love","affection","marriage","ememy","siblings"]

# split=(count%len(result))-1
# if split>=0:
#     right =result[split+1:]
#     left=result[:split]
#     result = right+left
# else:
#     result[:len(result)-1] 
# 
# 
# 
# 
# 
# 
#    
# def remove_matching_word(l1, l2):
#     i = 0
#     while i < len(l1):
#         j = 0
#         while j < len(l2):
#             if l1[i] == l2[j]:
#                 c = l1[i]
#                 l1.remove(c)
#                 l2.remove(c)
#                 return l1 + ["*"] + l2, True
#             else:
#                 j += 1
#         i += 1
#     return l1 + ["*"] + l2, False

# p1 = input("Enter the first name: ").lower().replace(" ", "")
# p2 = input("Enter the second name: ").lower().replace(" ", "")

# l1 = list(p1)
# l2 = list(p2)

# processed = True
# while processed:
#     con_list, processed = remove_matching_word(l1, l2)
#     star_index = con_list.index("*")
#     l1 = con_list[:star_index]
#     l2 = con_list[star_index + 1:]

# count = len(l1) + len(l2)
# result = ["friends", "love", "affection", "marriage", "enemy", "siblings"]

# split = (count % len(result)) - 1

# if split >= 0:
#     result = result[split + 1:] + result[:split]
# else:
#     result = result[:len(result) - 1]

# print("Relationship status:", result[0])




# def missing(l):
#     count=0
#     a=0
#     for i in range(l[-1]+1):
#         count+=i
#     for j in range(len(l)):
#         a=a+l[j]   
#     return count-a       
# l=[0,1,2,4]
# print(missing(l