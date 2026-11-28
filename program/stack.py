'''
This is Menu driven program of stack. Stack is implemented using list.
Object oriented concept is used here. stack class is created with data members a list, top.
'''
class stack:
    def __init__(self):
        self.stk=[0]*10
        self.top=-1
    def push(self):
        print('push function')
        if self.top==9:
            print('stack full')
            return
        else:
            item=int(input('enter a number'))
            print(self.top)
            self.top=self.top+1
            self.stk[self.top]=item
             
    def pop(self):
        print('pop function')
        if self.top==-1:
            #print("stack empty")
            return "F"
        else:
            item=self.stk[self.top]
            self.top=self.top-1
            return item
    def display(self):
        print('display function')
        if self.top==-1:
            print("stack empty")
            return
        else:
            for i in range(self.top,-1,-1):
                print(self.stk[i])

def main():
    ch='Y'
    st=stack()
    while True:
        print("Press 1 for inserting an element")
        print("Press 2 for deleting an element")
        print("Press 3 for displaying elements of stack")
        ch=int(input())
        if ch==1:
            st.push()
        elif ch==2:
            i=st.pop()
            if i=='F':
                print('stack empty')
            else:
                print('popped item is:',i)
        elif ch==3:
            st.display()
        else:
            break

if  __name__=='__main__':
    main()

        
        
