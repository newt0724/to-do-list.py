# project1 :- creating a to do list for user that is easy to use 
import pandas as panda
list1= []
print("Konnichiwa, Welcome")
while True:
    choice= input ('''choose 'add' to add task
choose 'view' to view all task
choose 'update' to update task
choose 'remove' to remove task
choose 'exit' to exit this all
\nenter what you want= ''')
    if choice=='add':
        a=input("\nenter the task1 you want= ")
        list1.append(a)
    
    elif choice=='view':
        if list1==[]:
            print("you haven't added any thing yet\n")
        
        else :
            df=panda.DataFrame(list1)
            print("your list is")
            print(df)
            
    elif choice=='update':
        print(df)
        select=int(input("select the number= "))
        give=input("add task")
        list1[select]=[give]
        
    elif choice==remove:
        select1=input("enter the task name= ")
        list1.pop(select1)
       
    
    else:
        print("thank you for using your to do list,Arigatou gozaimasu")
        break