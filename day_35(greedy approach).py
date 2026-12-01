# greedy approach - activity selection 
'''n = int(input("Enter number of activities : "))
activities = []
for i in range(n):
    start , end = map(int,input("start time - end time ").split())
    activities.append((start,end))
activities.sort(key = lambda x:x[1])
selected = []
last_end = 0
for start,end in activities:
    if start>=last_end:
        selected.append((start,end))
        last_end=end
print("selected activites ")
for activity in selected:
    print(activity)
print('approved activites : ',len(selected))'''

# coin exchange in greedy approach
coins = list(map(int,input("Enter coin denomination : ").split()))
amount=int(input("enter amount :")) 
coins.sort(reverse=True)
count=0
selected = []
for coin in coins:
    if amount>=coin:
        n=amount//coin
        count+=n
        amount%=coin
        selected.append((coin,n))
print("coins selectd : ")
for coin , n in selected:
    print(coin,"x",n)
if amount == 0:
    print("maximum number of coins : ",count)
else:
    print("Exact number cannot be formed")
