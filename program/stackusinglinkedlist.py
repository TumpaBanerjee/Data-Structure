'''
This is Menu driven program of stack. stack is implemented using linked list.
Object oriented concept is used here. stack class is created with data members a linked list, top and start
'''
#Create node class
class node:
    def __init__(self,item):
        self.info=item
        self.link=None
class stack:
    def __init__(self):
        self.start=None
        self.top=None
    def push(self,item):
        nd=node(item)
        if self.start==None: # if stack is empty
            self.start=nd
            self.top=nd
            return
        self.top.link=nd # connect new node with top of the stack
        self.top=nd        # new node will become top of the stack
                         
    def pop(self):
        if self.start==None:   # if stack is empty there is nothing to pop
            print("Stack is empty")
            return
        temp=self.start
        if self.start==self.top:    # if single node exists
            item=self.start.info
            self.start=self.top=None  # stack will become empty after deleting single node
            del temp
            return item
        while temp.link!=self.top:     # find out top of the stack
            temp=temp.link
        item=self.top.info
        self.top=temp
        temp=temp.link
        self.top.link=None     #remove top of the stack from stack
        del temp
        return item
        
        
    def display(self):
        temp=self.start
        if temp==None:
            print("Stack is empty")
            return
        while temp!=None:
            print(temp.info)
            temp=temp.link
        
def main():
    st=stack()
    while True:
        print("Press 1 to push an elementon stack")
        print("Press 2 to delete an element from stack")
        print("Press 3 for displaying elements of stack")
        ch=int(input())
        if ch==1:
            item=input("Enter your item:")
            st.push(item)
        elif ch==2:
            i=st.pop()
            if i=='F':
                print('stack empty')
            else:
                print('deleted item is:',i)
        elif ch==3:
            st.display()
        else:
            break

if  __name__=='__main__':
    main()

        
        
