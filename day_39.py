#left view of a tree
'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
root=node(1)
root.left=node(2)
root.right=node(3)
root.left.left=node(4)
root.left.right=node(5)
root.right.left=node(6)
root.right.right=node(7)
queue=[root]
while queue:
    n=len(queue)
    for i in range(n):
        temp=queue.pop(0)
        if i == 0:
            print(temp.data,end=" ")
        if temp.left:
            queue.append(temp.left)
        if temp.right :
            queue.append(temp.right)'''


#right view of the tree 
'''class node :
    def __init__(self,data):
        self.data=data
        self.left = None
        self.right = None
root=node(1)
root.left=node(2)
root.right=node(3)
root.left.left=node(4)
root.left.right=node(5)
root.right.right=node(7)
root.right.left=node(6)
queue=[root]
while queue:
    n=len(queue)
    for i in range(n):
        temp=queue.pop(0)
        if i==n-1:
            print(temp.data,end=' ')
        if temp.left:
            queue.append(temp.left)
        if temp.right:
            queue.append(temp.right)'''

#top view of the tree

class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
root=node(1)
root.left=node(2)
root.right=node(3)
root.left.left=node(4)
root.left.right=node(5)
root.right.left=node(6)
root.right.right=node(7)
queue=[(root,0)]
result={}
while queue:
    temp,hd=queue.pop(0)
    if hd not in result:
        result[hd] = temp.data
    if temp.left:
        queue.append((temp.left,hd-1))
    if temp.right:
        queue.append((temp.right,hd+1))
for i in sorted(result):
    print(result[i],end=' ') 
