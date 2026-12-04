# 1)A candy jar can hold a maximum of 10 candies (N=10) and must be refilled to full whenever the remaining candies reach 5 or fewer (K=5). Accept the customer's order, validate the input, update the jar, and display the candies sold and candies left.
'''n = 10      # Maximum capacity of the candy jar
k = 5       # Minimum limit for refilling the jar
candies = n             
order = int(input('Enter the number of candies to be sold: '))          
if order <= 0 or order > candies-k:                
    print('INVALID INPUT')                         
else:                                               
    candies=candies - order                         
    print('NUMBER OF CANDIES SOLD:', order)         
    print('NUMBER OF CANDIES LEFT:', candies)      
    if candies <= k:                                
        candies = n                                 
        print('JAR REFILLED:')                   
    print('CANDIES AVAILABLE IN THE JAR:', candies) '''


#2)An automobile company manufactures two types of vehicles: two-wheelers and four-wheelers. Given the total number of vehicles (V) and the total number of wheels (W), write a Python program to calculate how many two-wheelers and four-wheelers the company needs to manufacture. If the given inputs are invalid, print "INVALID INPUT".
'''v=int(input())
w=int(input())
if w<2 or w%2!=0 or v>w:
    print('Invalid Input')
else:
    fw=(w-(2*v))//2
    tw = v-fw
print('Number of two wheeler vehicles:', tw)
print('Number of four wheeler vehicles:', fw)'''


#3) A parking lot has R rows and C columns, where 0 represents an empty parking space and 1 represents an occupied parking space. Write a Python program to find and print the row number that contains the maximum number of occupied parking spaces (1s)
r = int(input('Enter rows : '))
c = int(input('Enter columns : '))
arr = []
for i in range(r):
    row = []
    for j in range(c):
        value = int(input())
        if value != 0 and value != 1:
            print('Invalid Input')
            exit()
        row.append(value)
    arr.append(row)
max_count = 0 
result = 0
for i in range(r):
    count = 0
    for j in range(c):
        if arr[i][j] == 1:
            count += 1
            result = i+1
print(result)