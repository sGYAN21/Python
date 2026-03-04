#      *
#     ***
#    *****
#   *******
#  *********
#   *******
#    *****
#     ***
#      *
n = int(input("Enter the number"))
a = n
for i in range(a):
    print(" "*a, "*"*(2*i-1))
    a = a-1
a = n
for i in range(a):
    print(" "*i, "*"*(2*a-1))
    a = a-1
