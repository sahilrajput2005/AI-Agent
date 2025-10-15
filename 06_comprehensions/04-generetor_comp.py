"""
Genertors = (expressio for item in iterable if condtion)

[x for x in items] => makes entire list in memory
(x for x in item) => like a stream 

"""
daily_sales = [5,10,12,34,22,3,5,43,22,45,67,24,1,22,3,49,3,4,5,67,9,90,73,42,34,67,89,10,14,12,33,56,33,27,35,32,45,78,43,44,65,54,52,51 ,12,34,69,31,42,54,69,92,10,73,92,94,67,89,10,14,12,33,56,33,27,35,32,45,18,13,24,25,54,52,5]

total_cups = sum(sale for sale in daily_sales if sale > 5)

print(total_cups)