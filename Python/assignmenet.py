# # # def isprime(l):
# # #     n=len(l)
# # #     p=[]
   
# # #     for i in l:
# # #          count=0
# # #          if i==1 or i==0:
# # #            count=+1  
# # #          else:    
# # #           for j in range(2,i):
# # #            if i%j==0:
# # #               count+=1
# # #          if count==0:
# # #            p.append(i)    
# # #     return p
# # # # print(isprime([1,67,3,5,7,9,4,8]))
# # # def prime(n):
# # #   p=[]
# # #   for i in range(n):
# # #     count=0
# # #     if i==1 or i==0:
# # #        count=+1  
# # #     else:    
# # #      for j in range(2,i):
# # #       if i%j==0:
# # #         count+=1
# # #     if count==0:
# # #      p.append(i)
# # #   return p
# # # # print(prime(32))

    
     

# # # def primes_galore(L):
# # #    L.sort()
# # #    count=0
# # #    a=isprime(L)
# # #    b=prime(len(L))
# # #    for i in range(len(L)):
# # #       if i in b:
# # #          if L[i] in a:
# # #             count+=1
# # #    return count






# # def is_prime(n):
# #     if n < 2:
# #         return False
# #     for i in range(2, int(n**0.5)+1):
# #         if n % i == 0:
# #             return False
# #     return True

# # def primes_galore(L):
# #     count = 0
# #     for i in range(len(L)):
# #         if is_prime(i) and is_prime(L[i]):
# #             count += 1
# #     return count

# # # Example usage
# # print(primes_galore([1, 3, 11, 18, 17, 5, 6, 8, 10]))
# # print(primes_galore([3, 4, 17, 19, 23, 4, 18, 23, 20, 29, 37, 41, 19, 83]))
# #   # Output: 3



# # from collections import deque
# # def solution(str):
# #     st=deque()
# #     for  i in range(len(str)):
# #         if str[i]=='(' or str[i]=="[" or str[i]=='{' :# if str in '({[':
# #             st.append(str[i])
# #         else:
# #             if(len(st)==0):
# #                 return False
# #             if  (st[-1]=="(" and st[i]==")") or \
# #                 (st[-1]=="[" and st[i]=="]") or \
# #                 (st[-1]=="{" and st[i]=="}")    :
# #                 st.pop()     
# #             else:
# #              return False
# #     return len(st)==0
# # print(solution("([{}])"))


# # def vowel(L):
# #     p =[]
# #     max=float("-inf")
# #     for i in range(len(L)):
# #       count=0
# #       for word in L[i]:
# #          for ch in word:
# #             count+=1
# #       if max<=count:
# #          p.append(L[i])
# #          if len(p)>0:
# #             p.remove(p[0])
# #     return p        


   






# # words=input("enter").split(',')
# # max_len=max(len(word) for word in words)
# # words.reverse()
# # for word in words:
    
# #     if max_len==len(word):
# #         print(word)
# #         break


# def task(l,n):      
#  words=l.split(" ") 
#  words.sort()
#  count=0
#  pre=words[0]
#  for word in words:
#      if word==pre:
#         count+=1
#      else:
#         pre=word
#         print(pre)
#         if count==n: 
#             return True
#         count=1    
#  return count==n
# l="this sentence will evaluate to false as there is no word which occurs twice "   
# n=2         
# print(task(l,n))          
# 






# /by me
# station_dict={}

# n=int(input("azdf"))
# for i in range(n):
#     a=input().strip()
#     station_dict[a]
#     b=int(input())
#     dict={}
#     for  j in range(b): 
#         c,d=input().split(',')
#         dict[c]=int(d)
#         station_dict[a]=dict
# print(station_dict)         

# n = int(input())
# station_dict = {}
# chatgpt
# for _ in range(n):
#     train_name = input().strip()
#     m = int(input())
#     compartments = {}
#     for _ in range(m):
#         comp, passengers = input().split(",")
#         compartments[comp] = int(passengers)
#     station_dict[train_name] = compartments

# # print in sorted key order
# ordered = {k: station_dict[k] for k in sorted(station_dict)}
# # print(ordered, end="")


# labels = ['Python', 'Java', 'C++', 'JavaScript']  # Labels for each slice
# sizes = [40, 25, 20, 15]                          # Corresponding sizes (percentages)

# plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
# # - `autopct='%1.1f%%'` shows percentage with 1 decimal place
# # - `startangle=140` rotates the chart for better visual balance

# plt.title("Pie Chart")                            # Adds a title
# plt.axis('equal')                                 # Ensures the pie is a perfect circle
# plt.show()                                        # Displays the chart/



# def matrix(n,M,i,j):
    # new=[]
    # for row in range(n):
    #     if row!=i:
    #         a=[]
    #         for col in range(n):
    #             if col!=j:
    #                 a.append(M[row][col])
    #         new.append(a)        
    # return new

# #  or
# #     return [[M[row][col] for row in range(3) if row !=i] for col in range(3) if col!=j]/

# # M=[[1, 2, 3],
# #      [4, 5, 6],
# #      [7, 8, 9]]
# # print(matrix(3,M,2,2))

# # dicta={}
# # for _ in range(8):
# #     l=input("").split(',')
# #     dicta[l[0]]=len(l)-1
# # sorted_dict1=dict(sorted(dicta.items(), key= lambda item:item[1],reverse=Ture))
# # print(sorted_dict1)    
# import cv2
# import numpy as np


# img = cv2.imread(r"C:\Users\shyam\yash_raj_patel'sdocument\rose.jpg") 

# resized = cv2.resize(img, (300, 300))


# rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)


# blurred = cv2.GaussianBlur(img, (7, 7), 0)

# kernel = np.array([[0, -1, 0],
#                    [-1, 5,-1],
#                    [0, -1, 0]])
# sharpened = cv2.filter2D(img, -1, kernel)


# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# thresholded = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# # Display results
# cv2.imshow('Original', img)
# cv2.imshow('Resized', resized)
# cv2.imshow('Rotated', rotated)
# cv2.imshow('Blurred', blurred)
# cv2.imshow('Sharpened', sharpened)
# # cv2.imshow('Thresholded', thresholded)

# cv2.waitKey(1005555)
# cv2.destroyAllWindows()