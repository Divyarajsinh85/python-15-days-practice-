#Print all primes up to N (N from input()).
n=int(input("Enter a number: "))
if n >= 1 :
    print("eligable for next step:")
else :
    print(" not eligable for next step:")
for i in range(2,n):
    if n%i == 0:
        print("not prime")
        break
else:
        print("prime")
    







