from collections import deque

# def solution(s):
#     st = deque()
#     for i in range(len(s)):
#         if s[i] in '([{':
#             st.append(s[i])
#         else:
#             if len(st) == 0:
#                 return False
#             if (st[-1] == '(' and s[i] == ')') or \
#                (st[-1] == '[' and s[i] == ']') or \
#                (st[-1] == '{' and s[i] == '}'):
#                 st.pop()
#             else:
#                 return False
#     return len(st) == 0

# print(solution("([{}])"))  # Output: True
def insert(L, x):
    l1 = []
    inserted = False
    for i in range(len(L)):
        if not inserted and x < L[i]:
            l1.append(x)
            inserted = True
        l1.append(L[i])
    if not inserted:
        l1.append(x)
    return l1

print(insert([10, 20, 30, 40], 25))   
#   multiple of two aaray
n=int(input(""))
a=[]
for _ in range(n):
    a.append(list(map(int,input("").split(','))))
b=[]
for i in range(n):
    b.append(list(map(int,input("").split(','))))
c=[]
for _ in range(n):
    row=[]
    for i in range(n):
        c.append(0)
for i in range(n):
    for j in range(n):
        for k in range(n):
            c[i][j]+=a[i][k]*b[k][j]
for i in range(n):
    for j in range(n):
        print(c[i][j])  