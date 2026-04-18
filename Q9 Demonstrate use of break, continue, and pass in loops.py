# break: stop at 5
for i in range(1, 10):
    if i == 5:
        break
    print(i, end=" ")
print("\n---")

# continue: skip 5
for i in range(1, 10):
    if i == 5:
        continue
    print(i, end=" ")
print("\n---")

# pass: placeholder
for i in range(3):
    if i == 1:
        pass  # do nothing
    print(i)