items = ["apple","banana","cherry","grape","apple","cherry","grape"]

for item in range(0,len(items)):
    for item2 in range(item,len(items)):
        if item==item2:
            continue
        if items[item]==items[item2]:
            print(items[item])
            break
        else:
            continue