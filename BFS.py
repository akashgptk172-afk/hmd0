class stack:
    items=[]
    def __init__(self):
        self.items=[]
    def isempty (self):
        return self.items==0
    def push (self,item):
        self.items.append(item)
    def pop (self):
        return self.items.pop()
    def size (self):
        return len(self.items)
    def display (self):
        return self.items
s=stack()
while (True):
    print("stack operation")
    ch=int(input("1.push   2.pop      3.size     4.display      5.exit"          "enter your choice"))
    if (ch==1):
        val=int(input("enter the value to append"))
        s.push(val)
    elif (ch==2):
        print("poped item is :" ,s.pop())
    elif (ch==3):
        print("size of the items is ",s.size())
    elif(ch==4):
        print("total items in the stack", s.display())
    else:
        break;
           
                 
    
        uifuisarioasyufioa