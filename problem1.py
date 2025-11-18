# programme to calculate simple interest


def calculated_interest(principal,years):
    rate = 0.05
    interest = principal*rate*years
    return interest

principal = int(input("p: "))
years = int(input("y: "))

total_interest = calculated_interest(principal,years)
print(f"{total_interest:.2f}")



# programme to reverse the sentense

def reverse_string(s):
    return s[::-1]
s = input("Enter the sentence: ")
print(reverse_string(s))

