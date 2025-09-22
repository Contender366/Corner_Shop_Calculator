# List of item names sold at a store
items = ['Bubblegum', 'Toffee', 'Ice cream', 'Milk chocolate',
         'Doughnut', 'Pancake']

# Corresponding sales revenue for each item
sales = [202, 118, 2250, 1680, 1075, 80]

# Print header for earned amount
print('Earned amount:')

# Loop through the items and print each item with its sales revenue
for i in range(len(items)):
    print(f'{items[i]}: ${sales[i]}')

print('\n')  # Print a newline for separation

# Calculate total income by summing all sales
income = sum(sales)

# Print total income
print(f'Income: {income}')

# Prompt user to input staff expenses and convert to integer
staff_expenses = int(input('Staff expenses:\n'))

# Prompt user to input other expenses and convert to integer
other_expenses = int(input('Other expenses:\n'))

# Calculate net income after subtracting expenses from income
net_income = income - staff_expenses - other_expenses

# Print the final net income
print(f'Net income: ${net_income}')
