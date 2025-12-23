import random
count = 0

def code():
    a = {"HP":1,"MP":1,"ATK":1,"DEF":1,"SPD":1,"MAG":1}
    sum = 0
    for i in a:
        a [i] = random.randint(10,1000)
        sum += a [i]

    a["Lv"] = sum//10
    return a
b = {"スライム":0, "ゴブリン":0, "スライムキング":0,"スケルトン":0,"ゾンビ":0}
for i in b:
    b[i] = code()

print(b)