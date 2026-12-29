print("======[ Saving records for 12 months ]=======")

saving = 50
total_saving = 0

for months in range(1, 13):
    total_saving += saving
    print(f"Month {months}: {total_saving}")
print(f"The total saving : {total_saving}")