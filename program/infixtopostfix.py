#Create node class
class stack:
    def __init__(self):
        self.stk=[0]*10
        self.top=-1
    def push(self,item):
        #print('push function')
        if self.top==9:
            print('stack full')
            return
        else:
            #item=int(input('enter a number'))
            print(self.top)
            self.top=self.top+1
            self.stk[self.top]=item
             
    def pop(self):
        #print('pop function')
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

def precedence(op):
    if op in ['+','-']:
        return 1
    elif op in ['*','/','//']:
        return 2
    else:
        return 3
def main():
    infix=['(', '(', '12', '/', '(', '15', '+', '6', ')', ')', ')']
    #infix=['(','(','2','+','5',')','/','4',')']
    #infix=['(','2','+','4',')']
    stk=stack()
    i=0
    postfix=list()
    print(infix)
    print(len(infix))
    while i<len(infix):
        sym=infix[i]
        i=i+1
        if sym=="(":
            stk.push(sym)
            
        elif sym in ['+','-','*','/','//','**','^']:
            topvalue=stk.pop()
            print('top of the stack:',topvalue)
            if topvalue=='(':
                stk.push(topvalue)
                stk.push(sym)
            elif topvalue not in ['+','-','*','/','//','**','^']:
                stk.push(topvalue)
                stk.push(sym)
            else:
                precedence_top=precedence(topvalue)
                precedence_sym=precedence(sym)
                if precedence_top>=precedence_sym:
                    stk.push(sym)
                    postfix.append(topvalue)
                else:
                    stk.push(topvalue)
                    stk.push(sym)
        elif sym in [')']:
            top=stk.pop()
            while top not in ['(',None]:
                if top==None:
                    break
                print('top:',top)
                postfix.append(top)
                top=stk.pop()
            
        else:
            postfix.append(sym)
        print('symbol encountered:',sym)
        print('postfix:',postfix)
        print("stack content:",stk.display())
        #ch=input("press any key")
    
    print(postfix)
    

if __name__=="__main__":
    main()













        
