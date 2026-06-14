Tasks=[]

def menuList():
    print("Task management")
    print(".........................")
    print("1. Add Work ")
    print("2. Show Works ")
    print("3. Delete Work ")
    print("4. Exit")
    print(".........................")
    


while True:
    menuList()
    Choice = (input("Your choice? "))
    
    if Choice == "1":
        NewWork = input(" Enter New Work : ")
        print("Your work has been registered")
        Tasks.append(NewWork)
        
    
    elif Choice == "2":
        print("Your Works : ")
        for k,v in enumerate(Tasks , start=1):
            print(f"{k}. {v}")
            
    elif Choice == "3":
        delete_Work = int(input( "Enter Num Work for Delete ? "))
        
        index = delete_Work - 1
        if 0 <= index <len(Tasks):
            removed = Tasks.pop(index)
            print(removed, "Deleted")
        else:
            print("Invalid Number ")
    
    elif Choice == "4":
        print("see you later " )
        break
           
    else:
        print("somthing is wrong ")
            
                  
    
        
        
        
        
            
    
    
    
        
    