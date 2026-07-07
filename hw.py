def countUp(n):
    if n> 20:
        return
    print(n, end=' ')
    countUp(n+1)
    print()
    print()

countUp(0)

def countDown(n):
    if n == 0:
        print('timesUP!')
        return
    print(n, end=' ')
    countDown(n-1)

countDown(30)