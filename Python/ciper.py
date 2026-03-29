# import string
# dict={}

# letter=string.ascii_letters
# for i in range(len(string.ascii_letters)-1):
#     dict[letter[i]] = letter[i+1]
# print(dict)
# with open("file1.txt","a") as f:
#     data=f.read()
 
# c= dict[data]
# print(c)



# Input:

# HELLO
# 3

# import string
# def message(data1,n):
#   dict={}
  
#   letter=string.ascii_uppercase
#   data=[]
#   for i in range(len(letter)):
#     dict[letter[i]] = letter[(i+n)%len(letter)]
#   for word in data1:
#        for ch in word:
#          if ch in dict:
         
#           data.append(dict[ch])
#          else:
#            data.append(ch) 
#        data.append(" ")    
#   return ''.join(data).strip()

# data=input("enter the string").upper()
# data1=data.strip().split()
# n=int(input("entertne no"))
# c=message(data1,n)
# print(c)



# text = ['apple', 'banana', 'cherry']

#  # Output: ['apple', 'banana', 'cherry']
# print(type(text))

y=ord("+")
print(y)