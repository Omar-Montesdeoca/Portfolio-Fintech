company_name = str(input("Enter the company name: "))
year_incomes = float(input("Enter the year incomes: "))
anual_expenses = float(input("Enter the anual expenses: "))
loan_amount = float(input("Enter the loan amount: "))
net_profit = year_incomes - anual_expenses
debt_limit = net_profit * 0.3
max_limit = net_profit * 0.5
if net_profit <= 0:
    print(f"Loan denied. The company {company_name} is not profitable.")
elif loan_amount <= debt_limit:
    print(f"Your loan of {loan_amount:.2f}€ has been approved.")
elif loan_amount <= max_limit:
    print(f"Loan approved with conditions, the company needs a endorsement or additional warranty. The company {company_name} can take a loan of up to {max_limit:.2f}€.")
else:
    print(f"Loan denied. The requested loan amount exceeds the maximum limit based on the company's net profit. The company {company_name} can take a loan of up to {max_limit:.2f}€ with conditions.")