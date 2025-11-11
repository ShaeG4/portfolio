class Expense:
    def __init__(self, name, amount, category):
        self.name = name
        self.amount = amount
        self.category = category


expense_file_path = "expenses.csv" #file path to store expenses
def main() : #when main fuction is called, it will run cell functions one by one making the tracker
    print(f"Running exepnse tracker")

    #get user to input expense details
    user_input_expense()
    #write it into a file 
    save_expense_file(Expense,expense_file_path)
    #read the file and then summeriase the expenses
    summeriase_expenses()
   

def user_input_expense():
    print(f"Getting user enxpense")
    expense_name = input("Enter expense name:") #using pythons input function to get the user input and storing it in a variable expense_name
    
    
    #creating expense variable = Expense_amount
    expense_amount = float(input("enter expense amount:")) #all input is stored as string by default so we need to convert it to float or int if we want to do calculations
    
    
    #getting catagory, we only one a set amount of catagories and for the user to choose from one of them, we dont want them to enter their own catagory as it can lead to bad things happening like house and rent when it can mean the same thing 
    expense_catagories = ["Food🥘","home🏡","Work🧳","entertainment🥳","miscallaneous"] #list of catagories
    while True: 
        print("select a categort:")
        for i, category_name in enumerate(expense_catagories): #using eumerate to get index and value of each catagory in the list
            print(f"  {i+1}.{category_name}") #printing index and catagory name
        
        value_range=f"[1 -{len(expense_catagories)}]"
        selected_index = int(input(f"Enter catagory number: {value_range}:")) - 1  # things that users can to select can give a value of range so 1-5, added the -1 because index list starts at 0

        if selected_index in range(len(expense_catagories)): #rather than harcoding the number, want to bound to the expense_catagories list using len, bad deisgn if you have to update code in multiple places
        
            new_expense = Expense(expense_name, expense_amount, expense_catagories[selected_index])  #thank you co pilot
            return new_expense
        else: #not breaking the loop if invalid input. eg if user enters 6 when there are only 5 catagories or a negative number or a letter
            print(f"Invalid Selction. Try again")
        
        
        
    
    
def save_expense_file(expense: Expense, expense_file_path):
    print(f'Saving user expense: {Expense}, to {expense_file_path}')
    with open(expense_file_path, "a") as f:
        f.write(f"{expense.name},{expense.amount},{expense.category}\n") #writing to file in csv format, each value separated by a comma, \n is new line character so each expense is on a new line
   
def summeriase_expenses():
    print(f'Summeriasing expenses')
    
if __name__ == "__main__": #name is a special variable in python that is == main when it is run directly instead of importing it. putting this condition allows def main to run directly
    main()
