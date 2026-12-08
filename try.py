Q = [25, 35, 58, 25, 98, 66, 25, 88, 66, 35,50,12,100,200,300,400,500]

# 1. Unique values (keeps original order)
T = []
for X in Q:
    if X not in T:
        T.append(X)
print("Unique values:", T)
print("Sum of unique:", sum(T))

# 2. Count how many times each value appears
counts = {}
for X in Q:
    counts[X] = counts.get(X, 0) + 1
print("Counts:", counts)

# 3. Find only the values that were duplicated
duplicates = [k for k, v in counts.items() if v > 1]
print("Duplicates:", duplicates)

# 4. Basic statistics
print("Max:", max(T))
print("Min:", min(T))
print("Average:", sum(T) / len(T))
print("Sorted:", sorted(T))
print("Sorted (descending):", sorted(T, reverse=True))
