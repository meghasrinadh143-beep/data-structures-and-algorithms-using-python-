# monotonic stack 
# a) incressing order
# b) decreasing order

# monotonic stack for incressing order
'''arr = list(map(int,input("Enter elements : ").split()))
stack = []
for i in range(len(arr)):
    while len(stack)>0 and stack[-1]>arr[i]:
        stack.pop()
    stack.append(arr[i])
print("monotonic stack in incressing order :",stack)'''

# monotonic stack for decreasing order
'''arr=list(map(int,input("Enter elements : ").split()))
stack=[]
for i in range(len(arr)):
    while len(stack)>0 and stack[-1]<arr[i]:
        stack.pop()
    stack.append(arr[i])
print("monotonic stack in decreasing order :",stack)'''


# bitonic stack
# a) increasing order mountain order
# b)decreasing order valley order


#bitonic stack increasing order mountain order 
'''arr=list(map(int,input("Enter the elements : ").split()))
stack=[]
for i in range(0,len(arr),2):
    stack.append(arr[i])
for i in range(len(arr)-1,-1,-1):
    if i%2!=0:
        stack.append(arr[i])
print("bitonic stack in increasing order :",stack)'''

#bitonic stack valley order
arr=list(map(int,input('Enter the elements :').split()))
stack = []
for i in range(len(arr)-1,-1,-1):
    if i%2!=0:
        stack.append(arr[i])
for i in range(0,len(arr),2):
    stack.append(arr[i])
print("bitonic stack in valley order :",stack)    