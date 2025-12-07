class Node:
 def __init__(self,data):
    self.data=data
    self.next=None

class LinkedList:
 def __init__(self):
    self.head = None

 def push(self,new_data):
   new_data = Node(new_data)
   new_data.next = self.head
   self.head = new_data

 def insert(self,prev_node,new_data):
   if prev_node is None:
     return ValueError  
   new_node = Node(new_data)  
   new_node.next = prev_node.next
   prev_node.next = new_node 

 def append(self,new_data):
   new_node=Node(new_data)
   if self.head is None:
     self.head = new_node
     return
   last = self.head
   while(last.next):
     last = last.next

   last.next = new_node


 def print_Lest(self):
    item=self.head
    while(item):
      print(item.data)
      item=item.next


lest = LinkedList()    

first = Node(1)
second = Node(2)
third = Node(3)

lest.head = first
first.next = second
second.next = third
lest.push(0)
lest.insert(second,9)
lest.append(10)

lest.print_Lest()


