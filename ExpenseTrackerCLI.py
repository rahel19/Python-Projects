import datetime
from tabulate import tabulate
import os
expenselist=[]
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def addExpense():
    #for label,i in enumerate(expenselist,start=1):
        clear()
        total=0
        budget=float(input("Enter Your Budget "))
        expensename=input("Enter Expense Name ")
        expenseprice=float(input ("Enter the Price "))
        
        currentdate=datetime.datetime.now().strftime("%d/%m/%Y, %H/%M/%S")
       
        for i in expenselist:
                total=total+i['expenseprice']
                print(f"Remaining Expense {budget-total}")
                if total>budget:
                        print("You have finished your todays Budget!")
                        break
       
        expenselist.append({
                
                "expensename":expensename,
                "expenseprice":expenseprice,
                "currentdate":currentdate   
            })
        # print(f"        {i[expensename]}        {i[expenseprice]}         {i[currentdate]} ")
        print("Expense Added Successfully! ")
        
def viewExpense():
        clear()
        print("+++++++++Expense List+++++++++")
        headers=["No","Name","Price","Date and Time"]
        #for label,i in enumerate(expenselist,start=1):
                
                #data_to_display = [d.values() for d in expenselist]
        table_data = [[i, *d.values()] for i, d in enumerate(expenselist, start=1)]
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
                #print(f"{label}{i['expensename']}{i['expenseprice']}{i['currentdate']} ")
                
def mainmenu():
       while True:
                print("Expense Tracker System ")
                print("1.Add Expense")
                print("2.View Expense")
                print("3.Exit")
                userchoice=input("What Do U Want to DO? ")
                choice=int(userchoice)
                if choice==1:             
                    addExpense()
                    
                elif choice==2:
                    viewExpense()
                elif choice==3:
                    print("You have Exited the program!")
                    break
                    
                else:
                       clear()
                       print("Wrong Input!")
mainmenu()
