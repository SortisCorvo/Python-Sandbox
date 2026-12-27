import random

def DrawCats ():

    cats = [
        ("橘猫",   208, "( o.o )"),
        ("蓝猫",   75,  "( -.- ) zZ"),
        ("奶牛猫", 252, "( ●.● )"),
        ("粉猫",   205, "( ^ω^ )"),
        ("三花猫", 180, "( =^..^= )"),
        ("生气猫", 196, "( ¬_¬ )"),
    ]

    name, color, face = random.choice(cats)

    print(f"\033[38;5;{color}m")   # 设置颜色
    print(f"  {name}")
    print("  /\\_/\\")
    print(f" {face}")
    print("  > ^ <")
    print("\033[0m")               # 重置颜色