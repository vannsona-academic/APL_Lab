deposit = 50
interestRate_per_year = 3 / 100
interestRate_per_month = interestRate_per_year / 12
interest = 0
total_saving = 0

for i in range(1, 13):
    interest += total_saving * interestRate_per_month
    total_saving += (total_saving * interestRate_per_month) + deposit
    
    
    print(f"Month : {i} Deposit : {deposit} Interest : {interest} Total Saving : {total_saving}")