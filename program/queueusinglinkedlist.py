'''
This is Menu driven program of Queue. Queue is implemented using linked list.
Object oriented concept is used here. Queue class is created with data members a lined list, front and rear
'''
class node:
    def __init__(self,item):
        self.info=item
        self.link=None
class queue:
    def __init__(self):
        self.front=None
        self.rear=None
    def insertion(self,item):
        nd=node(item)
        if self.front==None:
            self.front=nd
            self.rear=nd
            return
        self.rear.link=nd
        self.rear=nd
                         
    def deletion(self):
        if self.front==None:
            print("Queue is empty")
            return
        temp=self.front
        item=self.front.info
        if temp==self.rear:
            self.front=self.rear=None
        else:
            self.front=self.front.link
        del temp
        return item
        
        
    def display(self):
        temp=self.front
        if temp==None:
            print("Queue is empty")
            return
        while temp!=None:
            print(temp.info)
            temp=temp.link
        
def main():
    st=queue()
    while True:
        print("Press 1 for inserting an element")
        print("Press 2 for deleting an element")
        print("Press 3 for displaying elements of queue")
        ch=int(input())
        if ch==1:
            item=input("Enter your item:")
            st.insertion(item)
        elif ch==2:
            i=st.deletion()
            if i=='F':
                print('queue empty')
            else:
                print('deleted item is:',i)
        elif ch==3:
            st.display()
        else:
            break

if  __name__=='__main__':
    main()

        
        
