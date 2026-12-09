savings_goal=float(input("how much do you want to save?"))
savings=[]
while True:
    monthly_savings=input("how much did you save this month?, add a sign to indicate the income/loss of the month ") 
    if monthly_savings.lower()=="done":
        #type "done" once you are finished"
        break
    savings.append(float(monthly_savings))
total_monthly_income=sum(savings)
if savings_goal>total_monthly_income:
    print("Savings goal not reached")
elif savings_goal==total_monthly_income:
    print("Savings goal achieved")
else: print("Well done, savings amount exceeded")