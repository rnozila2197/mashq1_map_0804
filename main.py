# 1
roy = [12, 3, 5, 1, 9, 7, 14]
print(roy)

a = list(map(lambda el: el * 2, roy))
print(a)

# 2
roy = ["lcm", "lqwonjhbcidco", "jkbcic"]
print(roy)

a = list(map(lambda el: el.upper, roy))
print(a)

# 3
roy = [2, 4, 1, 9, 5, 12, 9, 6]
print(roy)

a = list(map(lambda el: el * 2, roy))

# 4
roy = ["sadkjcn", "kjsbc", "snnsefs"]
print(roy)

a = list(map(lambda el: len(el), roy))
print(roy)

# 5
roy = ["sjcb"]
roy1 = ["okncdj"]



a = list(map(lambda el: roy + roy1))

# 6
sonlar = [-5, 3, -8, 12, -1]

natija = list(map(abs, sonlar))

print(natija)

# 7
sozlar = ["salom", "python", "dars", "map"]

natija = list(map(lambda s: s[::-1], sozlar))

print(natija)
