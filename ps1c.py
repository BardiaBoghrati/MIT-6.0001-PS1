starting_annual_salary = float(input('Enter the starting salary: '))

semi_annual_raise = 0.07
annual_return = 0.04
portion_down_payment = 0.25
total_cost = 1000000.0
down_payment = total_cost*portion_down_payment
timeline = 36 #In months

low = 0
high = 10000
numOfSteps = 0
while low <= high:
    numOfSteps += 1
    scaled_savings_rate = (low + high)//2
    savings_rate = scaled_savings_rate/10000
    months = 0
    savings = 0.0
    annual_salary = starting_annual_salary
    while months <= timeline:
        months += 1
        savings += (savings*annual_return/12) + (annual_salary/12*savings_rate)
        if months % 6 == 0:
            annual_salary += semi_annual_raise*annual_salary
    if abs(down_payment - savings) <= 100:
        break
    elif savings < down_payment:
        low = scaled_savings_rate + 1
    else:
        high = scaled_savings_rate - 1

if abs(down_payment - savings) <= 100:
    print('Best savings rate:', savings_rate)
    print('Steps in bisection search:', numOfSteps)
elif low <= 10000:
    print('Could not find a percentage savings rate to two decimals of accuracy')
else:
    print('It is not possible to pay the down payment in', timeline, 'months')