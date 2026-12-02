M = []
P = []
A = []
for i in range(10):
    n = int(input("Enter your marks here: "))
    M.append(n)
    if n >= 40:
        P.append(n)
    else:
        continue
    
avg = sum(M)/len(M) 
for l in range(len(M)):
    if M[l] >= avg:
        A.append(M[l])
    else:
        continue

print(max(M))
print(min(M))
print(avg)
print(len(P))
print(A)



