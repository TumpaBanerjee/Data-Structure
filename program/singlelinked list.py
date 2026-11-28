'''
This is Menu driven program of Single Linked List. Single linked list is implemented using
Object oriented concept.
Single liked list is a collection of homogeneous data. Data stored in a node. Each node has two parts:
information part and link part.
information part contains information
link part contains address of next node
linked list keep track only starting node.
Initially linked list is empty and start=None
'''
#Create node class
class node:
    def __init__(self,item):
        self.info=item
        self.link=None
#create linked list class
class SingleLinkedList:
    def __init__(self):
        self.start=None
    def display(self):
        nd=self.start
        if nd==None:
            print("Linked list is empty")
            return
        while nd!=None:
            print(nd.info,end=" ")
            nd=nd.link
    def insert_at_start(self,item):
        nd=node(item)
        nd.link=self.start
        self.start=nd
    def insert_at_last(self,item):
        nd=node(item) #create a node
        if self.start==None:  #if linked list is empty then insert the new node at at the starting position
            self.start=nd
            return
        temp=self.start # take the starting node in a temporary variable
        while temp.link!=None:   #traverse the list until last node reached
            temp=temp.link
        temp.link=nd     #insert last node at the last position
    def delete_last_node(self):
        if self.start==None:   #check weather linked list is empty 
            print("linked list is empty")
            return None
        temp=self.start
        if temp.link==None:   #check weather linked list contains single node
            item=temp.info
            self.start==None
            del temp
            return item
        else:
            while temp.link!=None: #find out last node
                prev=temp       #keep track of previous node
                temp=temp.link
            item=temp.info
            prev.link=None     #put None to the link part of last but one node
            del temp                #delete last node
            return item
    def delete_first_node(self):
        temp=self.start  #take start node to a temporary node
        item=temp.info
        self.start=temp.link # link start with 2nd node
        del temp            #delete temporary node
        return item
    def insert_by_pos(self,pos,item):
        if pos==1:    #if user wants to insert at first position then directly call insert_at_first function
            self.insert_at_start(item)
            return
        nd=node(item)
        cnt=0
        temp=self.start
        prev=temp
        while temp!=None and cnt<pos-1: # this loop helps to find out the prev node, after which we have insert new node
            prev=temp
            temp=temp.link
            cnt+=1
        prev.link=nd
        nd.link=temp
    def insert_by_item(self,item1,item):
        nd=node(item)
        temp=self.start
        prev=temp
        while temp!=None and temp.info!=item1: 
            print(temp.info,item1)
            prev=temp
            temp=temp.link
        if temp==None:
            prev.link=nd
            return
        else:
            prev.link=nd
            nd.link=temp
    def delete_by_pos(self,pos):
        if pos==1:    #if user wants to insert at first position then directly call insert_at_first function
            self.delete_first_node()
            return
        cnt=0
        temp=self.start
        prev=temp
        while temp!=None and cnt<pos-1: # this loop helps to find out the prev node, after which we have insert new node
            prev=temp
            temp=temp.link
            cnt+=1
        if temp==None:
            print('{} th node not found'.format(pos))
            return
        item=temp.info
        prev.link=temp.link
        del temp
        return item
    def delete_by_item(self,item):
        temp=self.start
        prev=temp
        while temp!=None and temp.info!=item: 
            print(temp.info,item1)
            prev=temp
            temp=temp.link
        if temp==None:
            print("Item not found")
            return
        else:
            prev.link=temp.link
            item=temp.info
            del temp
            return item

        
def main():
    ch='Y'
    st=SingleLinkedList()
    while True:
        print("Press 1 for inserting an element at the begining")
        print("Press 2 for inserting an element at the end")
        print("Press 3 for inserting an element by position")
        print("Press 4 for inserting an element by item")
        print("Press 5 to delete last node")
        print("Press 6 to delete first node")
        print("Press 7 to delete node by position")
        print("Press 8 to delete node by item")
        print("Press 9 for displaying elements of queue")
        ch=int(input())
        if ch==1:
            item=input("enter your item")
            st.insert_at_start(item)
        elif ch==2:
            item=input("enter your item")
            st.insert_at_last(item)
        elif ch==3:
            item=input("enter your item")
            p=int(input("enter position of new item"))
            st.insert_by_pos(p,item)
        elif ch==4:
            item=input("enter your item")
            item1=input("enter item nearby new item")
            st.insert_by_item(item1,item)
        elif ch==5:
            item=st.delete_last_node()
            print('Deleted node is:',item)
        elif ch==6:
            item=st.delete_first_node()
            print('Deleted node is:',item)
        elif ch==7:
            p=int(input("enter the position of the item to be deleted"))
            item=st.delete_by_pos(p)
            print(item)
        elif ch==8:
            p=input("enter the position of the item to be deleted")
            item=st.delete_by_item(p)
            print(item)          
        elif ch==9:
            st.display()
        else:
            break

if  __name__=='__main__':
    main()

        
        
