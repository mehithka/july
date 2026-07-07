print('dream recursion lab')
print('two rules of recursion')
print('1.Call your self with a SMALLER problem each time')
print('2. Have a base case to stop the CALLS')
print()

#BASE CASES in the activity

#count up stop when n passes 10
def count_up(n):
    if n >10: #base case nothing left to count
        return 
    print(n,end=' ')
    count_up(n+1)
    print()
    print()

#count down stop when n is 0
def count_down(n):
    if n == 0: #base case we have reached 0
        print('liftoff')
        return
    print(n,end=' ')
    count_down(n-1)

print("count down (builds down,unwinds up)")
count_down(5)
print()


#factorial stop when n is 0 or 1
def factorial(n):
    if n == 0 or n==1: #base case answer is known
        return 1
    return n * factorial(n-1)

print('factorial using recursion')
print('factorial(5) =', factorial(5))
print('factorial(4) =', factorial(4))
print('factorial(1) =', factorial(1))
print('factorial(0) =', factorial(0))
print()

# part 5 stack overflow -- what happens with no base call
#python has a default recursion limit of 1000 calls
#with out a base case the recursion will continue until the stack overflows and python will throw a RecursionError


import sys
print('puython recursion limit =', sys.getrecursionlimit(),'calls')

def no_base_case(n):
    print('call',n,end=' ')
    no_base_case(n+1)

sys.setrecursionlimit(1000)
try:
    no_base_case(1)
except RecursionError:
    print()
    print('RecursionError: maximum recursion depth exceeded in comparison')

sys.setrecursionlimit(1000)
print('RULE: Always have a base case to stop the recursion')