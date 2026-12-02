with open('input.txt', 'r') as f:
    lines = f.read().splitlines()

ids = { num: lines.count(num) for num in set(lines) }
ids = dict(sorted(ids.items(), key=lambda num: num[1], reverse=True))

_ = 1
result = [_ := _ * num for num in [int(key) for key in ids][-3::]][-1]
print(result)