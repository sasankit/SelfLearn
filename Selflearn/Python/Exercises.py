# Exercises - Revison
#List

# a = [10, 20, 30, 40]
# b = a
# b.pop(1)
# print(b)
# print(a)
# print(b[-2:])
# print(len(a))



#Tuple

# data = (101, [100, 200])
# data[1].append(300)
# print(data)


#Sets

# source = {1, 2, 3, 4, 5}
# target = {2, 4, 6}
# rejected = {3}
# print((source - target) - rejected)
# print(source & target)
# print((source | target) - (source & target))

# # 1,5
# # 2,4 - 1,2,3,4,5,6


#Dict

# data = [("DE", 100), ("FR", 200), ("DE", 50)]
# result = {}
# for country, amount in data:
#     result[country] = result.get(country,0) + amount
# print(result)

# sales = [
#     ("DE", 100),
#     ("FR", 200),
#     ("DE", 300),
#     ("FR", 50),
#     ("IT", 75)
# ]

# totals = {}

# for country, amount in sales:
#     totals[country] = totals.get(country, 0) + amount

# print(totals)


#WAP to count the occurence of the country in dictionary using dict and for loop

# countries = ["DE", "FR", "DE", "IT", "FR", "DE"]
# counts = {}
# for i in countries:
#      counts[i] = counts.get(i, 0) + 1
        
# print(counts)


# data = {"DE": 100, "FR": 200}

# print(data.get("IT", 50))

# data["DE"] = data.get("DE", 0) + 25
# data["IT"] = data.get("IT", 0) + 75

# print(data)

words = ["apple", "banana", "apple", "orange", "banana", "apple", "kiwi"]
counts = {}
for i in words:
    counts[i] = counts.get(i,0) + 1
print(counts)

common = max(counts, key=counts.get)
print(common) 

once = {}
for i,j in counts.items():
    if j > 1:
        once[i] = j
print(once)
#Conditional Logic

# amount = 250
# status = "failed"
# if amount > 100 or status == "success":
#     print("A")
# if amount > 100 and status == "success":
#     print("B")
# else:
#     print("C")


# A C

# total = 0
# for i in range(10, 1, -2):
#     if i % 4 == 0:
#         continue
#     total += i
# print("total", total)

# 10,8,6,4,2
# 8+4

#Deduplication

# ids = [101, 102, 101, 103, 102]
# seen = set()
# total = 0
# for i in ids:
#     print(total)
#     if i not in seen:
#         seen.add(i)
#     print("before add",total)
#     total += 50
#     print("after add", total)
# print(len(seen))
# print(total)

