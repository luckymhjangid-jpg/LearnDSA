class Node:
    def __init__(self,data):
        self.data = data 
        self.next = None


class SLINKlist:
    def __init__(self):
        self.head = None


    def insertAtBegin(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head = new_node

    def insertAtend(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = new_node

    def insertATspec(self,pos,value):
        new_node = Node(value)
        if pos == 1:
            new_node.next = self.head
            self.head = new_node
        else:
            count = 1
            temp = self.head
            prev = None
            while  temp.next is not None and  count < pos:
            
                prev = temp
                temp = temp.next
                count +=1
            if count < pos:
                print("Position index out of range")
                return
            prev.next = new_node
            new_node.next = temp


    def deleteATspec(self,pos):
        if pos == 1:
            self.head = self.head.next 

        else:
            count = 1
            temp = self.head
            prev = None
            while temp is not None and count <pos:
                prev = temp
                temp = temp.next
                count +=1
            prev.next = temp.next 

    def delval(self,val):
        if self.head.data == val:
            self.head = self.head.next
        else:
            temp = self.head
            prev= None
            while temp is not None:
                if temp.data == val:
                    break
                else:
                    prev = temp
                    temp = temp.next
                prev.next = temp.next
                return temp.data
            

                



      

        

    def print(self):
        temp = self.head
        while temp:
            print(temp.data)
            temp = temp.next

    def cons_sum(self):
        temp = self.head
        sum = 0 
        prev = None
        while temp is not None:
            sum = sum + temp.data
            temp = temp.next
        return sum

    def conc_sum(self):
        temp = self.head

        while temp is not None and temp.next is not None:
            print(temp.data + temp.next.data)
            temp = temp.next.next
  

    def concat(self,other):
        if self.head is None:
            self.head = other.head
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = other.head

    def delalternode(self):
        temp = self.head
        prev = None
        while temp.next is not None:
            temp.next = temp.next.next 
            temp = temp.next 

    def delmidnode(self):
        if self.head is None or self.head.next is None:
            self.head is None
        countnode = 0
        temp = self.head
        while temp:
            countnode +=1
            temp = temp.next 

        if countnode % 2 ==0:
            mid = countnode//2
        else:
            mid = (countnode//2)+1

        count = 0
        prev = None
        temp = self.head
        while temp:
            if count == mid:
                break
            else:
                count +=1
                prev = temp
                temp = temp.next
        prev.next = temp.next 
            


        


            

l1 = SLINKlist()
l1.insertAtBegin(10)
l1.insertAtend(20)
l1.insertAtend(30)
l1.insertAtend(40)
l1.insertAtBegin(34)

l2 = SLINKlist()
l2.insertAtend(99)
l2.insertAtBegin(88)

l1.delalternode()
l1.print()

