# import calendar
# dict={"yash":"01/07/20025" ,"ram":"02\05\2025"}
# for value in dict.values():
#    a=int(value[3:5])
#    b=calendar.month_name(a)
#    print(b)
for i in range(0,5):
    a="A"
    for j in range(0,5-i):
        print(chr(ord(a)+j))