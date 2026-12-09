# Using only arithmetic operators

c = int(input("Input change amount: "))
# Notes: 100, 50, 20, 10, 5, 2, 1

c100 = c // 100
c -= 100 * c100    # OR c %= 100

c50 = c // 50
c -= 50 * c50

c20 = c // 20
c -= 20 * c20

c10 = c // 10
c -= 10 * c10

c5 = c // 5
c -= 5 * c5

c2 = c // 2
c -= 2 * c2

c1 = c

n = c100 + c50 + c20 + c10 + c5 + c2 + c1
print("Number of notes:", n)