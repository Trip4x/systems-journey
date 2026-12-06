n = int(input())
step = 0
while step!=n:
    step +=1
print(f"Steps required in normal way {step}")
half_step = 0
while half_step<=n or n !=1:
    half_step += 1
    n = n//2
print(f"Steps required in halve way {half_step}")