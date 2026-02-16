
categories=["food" , "housing" , "transportation" ,"education" ,"entertainment" , "shopping" , "other"]

def add_expenses():
    new_expenses = input("enter the new expenses as date (yyyy-mm-dd)   amount  category    description     format ")
    item = new_expenses.split()
    new_expenses = item[0] + "\t" + item[1] + "\t" + item[2] + "\t" + item[3]
    if len(item) > 4:
        for i in range(4,len(item)):
            new_expenses = new_expenses + " " + item[i]
        with open("expenses.txt","a") as file:
            file.write(new_expenses + "\n")
    else:
        with open("expenses.txt","a") as file:
            file.write(new_expenses + "\n")


def view_expenses():
    with open ("expenses.txt","r") as file:
        type_expenses = file.read()
        print(type_expenses)

def categorize_expenses():
    for lst in ["food" , "housing" , "transportation" ,"education" ,"entertainment" , "shopping" , "other"]:
        with open("expenses1.txt" , "r") as file:
            for line in file:
                item=line.split()
                if item[2]==lst:
                    print(line)



def total_expenses():
    sum_total=0
    for i in ["Food","Housing","Transportation","Education","Entertainment","Shopping","Other"]:
        with open("expenses.txt","r") as file:                                                        #Computer reads the lines and if the category is food it sum up the expenses
                aline=file.readline()
                sum=0
                while aline:
                    items=aline.split()
                    if items[2]==i:
                        b=items[1]
                        sum= sum + float(b)
                    aline=file.readline()
        sum_total=sum_total+sum
    return sum_total


def bar_chart():
    for i in ["Food","Housing","Transportation","Education","Entertainment","Shopping","Other"]:
        with open("expenses.txt", "r") as file:
            aline = file.readline()
            sum = 0
            while aline:
                items = aline.split()
                if items[2]== i:
                    b = items[1]
                    sum =sum + float(b)
                aline =file.readline()
        if total_expenses()== 0:
            print(i + " "*(16-len(i)) + "□"*100)
        else:
            chart =chart=int(sum*100/total_expenses())
            print(i +" "*(16-len(i)) +"■"*chart +"□"*(100-chart))




def search_filter():
    search = input("enter the word what you are looking for:")
    with open("expenses.txt" , "r") as file:
        aline = file.readline()
        while aline:
            items = aline.split()
            for i in range(len(items)):
                if search.lower()== items[i].lower():
                    print(aline)
            aline = file.readline()





def budget_alerts():
    counter = 1
    for i in ["Food","Housing","Transportation","Education","Entertainment","Shopping","Other"]:
        with open("expenses.txt" , "r") as file:
            aline = file.readline()
            sum = 0
            while aline:
                items = aline.split()
                if items[2]== i:
                    b=items[1]
                    sum = sum + float(b)
                aline = file.readline()
        with open("budget.txt" , "r") as file:
            aline = file.read()
            budget =aline.split()
            c= budget[counter]
            if sum >= int(c)*90/100 and sum<=int(c):
                print("Your",i,"budget is almost expired! The money left from your budget is",int(c)-sum)
            elif sum>int(c):
                print("Your",i,"budget is exceed the budget!")
        counter=counter+2
        sum=0




menu="\n\nMENU\n-----\n1)Add Expenses\n2)View Expenses\n3)Categorized Expenses\n4)Bar Chart\n5)Search/Filter\n6)Budget Alarm\n7)EXIT\n"


active_input = 1
while active_input != "7":
    print(menu) 
    print("_____________________________________________________________________________________________________________")
    active_input = input("choose the operation number from the list:")
    if active_input == "1":
        add_expenses()
        print("_________________________________________________________________________________________________________")
        print("Press to enter to continue")
        input()
    elif active_input=="2":
        view_expenses()
        print("_________________________________________________________________________________________________________")
        print("Press to enter to continue")
        input()
    elif active_input == "3":
        categorize_expenses()
        print("_________________________________________________________________________________________________________")
        print("press to enter to continue")
        input()
    elif active_input == "4":
        bar_chart()
        print("_________________________________________________________________________________________________________")
        print("press to enter to continue")
        input()
    elif active_input == "5":
        search_filter()
        print("________________________________________________________________________________________________________")
        print("press to enter to continue")
        input()
    elif active_input == "6":
        budget_alerts()
        print("________________________________________________________________________________________________________")
        print("press to enter to continue") 
        input()    
  
    else:
        print("enter again") 
        print("press to enter to continue") 
        input() 
             

        



            