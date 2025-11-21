annual_salary = float(input('Enter your annual salary: '))
portion_saved = float(input('Enter the percent of your salary to save, as a decimal: '))
total_cost = float(input('Enter the cost of your dream home: '))
semi_annual_raise = float(input('Enter the semiannual raise, as a decimal: '))

portion_down_payment = 0.25
current_savings = 0.0
annual_return = 0.04

months = 0
while current_savings < total_cost*portion_down_payment:
    months += 1
    current_savings += (current_savings*annual_return/12) + (annual_salary/12*portion_saved)
    if months % 6 == 0:
        annual_salary += semi_annual_raise*annual_salary 


print('Number of months:', months)
