'''
This is Menu driven program of Circular Queue. Circular queue is implemented using list.
Object oriented concept is used here. CircularQueue class is created with data members a list, front and rear
'''
class CircularQueue:
    def __init__(self):
        self.size=5
        self.qu=[0]*self.size
        self.front=-1
        self.rear=-1
    def insertion(self):
        print('insert function')
        if (self.rear+1)%self.size==self.front:
            print('Circular queue full')
            return
        else:
            item=int(input('enter a number'))
            #print(self.rear)
            self.rear=(self.rear+1)%self.size
            self.qu[self.rear]=item
            if self.front==-1:
                self.front+=1
             
    def deletion(self):
        print('deletion function')
        if self.rear==-1:
            print("Circular queue empty")
            return "F"
        else:
            item=self.qu[self.front]
            if self.front==self.rear:
                self.front=-1
                self.rear=-1
            else:
                self.front=(self.front+1)%self.size
            return item
    def display(self):
        print('display function')
        if self.front==-1:
            print("Circular queue empty")
            return
        else:
            if self.front<self.rear:
                for i in range(self.front,self.rear+1):
                    print(self.qu[i],end=' ')
            else:
                for i in range(self.front,self.size):
                    print(self.qu[i],end=' ')
                for i in range(0,self.rear+1):
                    print(self.qu[i],end=' ')



def main():
    ch='Y'
    st=CircularQueue()
    while True:
        print("Press 1 for inserting an element")
        print("Press 2 for deleting an element")
        print("Press 3 for displaying elements of circular queue")
        ch=int(input())
        if ch==1:
            st.insertion()
        elif ch==2:
            i=st.deletion()
            if i=='F':
                print('Circular queue empty')
            else:
                print('deleted item is:',i)
        elif ch==3:
            st.display()
        else:
            break

if  __name__=='__main__':
    main()

        
        
