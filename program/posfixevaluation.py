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
def evaluate(A,B,op):
    if op=='+':
        return B+A
    elif op=='-':
        return B-A
    elif op=='*':
        return B*A
    elif op=='/':
        return B/A
    elif op=='//':
        return B//A
    elif op=='^':
        return B**A
    else:
        print('Invalid operator')
        return
def main():
    st=stack()
    print("Enter your postfix expression with space separated format and add # at end")
    value=' '
    while value!="#":
        value=input()
        if value in ['#']:
            break
        if value not in ['+','-','*','/','//','**','^']:    # if operand encounter convert it to integer and push ontostack
            st.push(int(value))
        else:                                   #if operator encounter then pop two element and perform operation and push it to stack
            A=st.pop()
            B=st.pop()
            #print(A,B)
            C=evaluate(A,B,value)
            st.push(C)
    item=st.pop()
    print('The result is: ',item)

if __name__=="__main__":
    main()

                            
                            
                            







    
