# EXPENSE TRACKER
ch='y'
while ch=='y':
    print("EXPENSE TRACKER")
    n=int(input("Enter Total no. of items : "))
    total=0
    for i in range(1,n+1):
        n=int(input(f"Enter the amount of item no. {i} : "))
        total+=n
    print("Your Total Expense is :",total)
    ch=input("Press 'Y' to track again : ").lower()