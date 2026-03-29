# import numpy as np
# a=np.array([[1,2,3],[4,5,6]])
# print(a.shape)


# a=np.zeros((2,3))
# print(a)
# b=np.ones((2,3))
# print(b)
# c=np.full((2,2),6)
# print(c)



# import numpy
# from PIL import Image
# im = Image.open("sc.png")
# pixelMap = im.load()
# img = Image.new(im.mode, im.size)
# pixeNew=img.load()


# def get_summary(trans):
#     summary = []
#     for entry in trans:
#         total = sum(item['Price'] * item['Qty'] for item in entry['Items'])
#         summary.append({'TID': entry['TID'], 'Cost': total})
#     return summary
# import ast
# trans_input = input()
# trans = ast.literal_eval(trans_input)
# print(get_summary(trans))/
# def prime(n):
#   p=[]
#   for i in range(2,n):
#     count=0
#     for j in range(2,i):
#       if i%j ==0:
#         count+=1
#     if (count==0):
#        p.append(i)
#   print(p)
#   return p    
# n=int(input("enter the number : "))
# ap=prime(n)
# o=[]
# for i in ap:
#     for j in ap:
#         if i<=j:
#            if i+j==n:
#             o.append((i,j))

# print(o)



    

def find_Min_Difference(L, P):
    L.sort()
    min_va=float('inf')
    for i in range(len(L)-P+1):
        curr=L[i+P-1]-L[i]
        min_v=min(min_v,curr)
    return min_v
print(find_Min_Difference([3,4,1,9,56,7,9,12,5],5))
    
    

# def list1 (a,b,L):
#       l1=[]
#       for i in range(a,b+1):
#         l1.append(L(i))
#       return l1 
    
# def list2 (a,b,L):
#       l2=[]
#       n=a+1
#       q=b+1
#       for i in range(n,q+1):
#         l2.append(L(i))
#       return l2
      
#       while j!=len(L):


#        c=min(a,b)











