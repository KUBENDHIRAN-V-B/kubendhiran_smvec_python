n = list(map(int, input("enter numbers: ").split()))
tar = int(input("target: "))
found = False
for i in range(len(n)):
    if tar == n[i]:
        print("search element found! with index n[%d]" % i)
        found = True
if not found:
    print("search element not found")

