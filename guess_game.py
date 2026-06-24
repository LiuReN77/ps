"""
猜数字游戏 — 核心版本
=====================
游戏规则：电脑随机想一个 1~100 的数，玩家来猜。
每猜一次，电脑会提示"大了"还是"小了"，直到猜对为止。
"""

import random


def main():
    # 1. 电脑随机出题
    answer = random.randint(1, 100)
    times = 0

    print("\n🎯 我心里想了一个 1~100 的数，你猜猜看？")

    # 2. 循环猜，直到猜对
    while True:
        try:
            guess = int(input("你的猜测: "))
        except ValueError:
            print("⚠️ 请输入数字！")
            continue

        times += 1

        if guess < answer:
            print("  📈 小了，再大一点")
        elif guess > answer:
            print("  📉 大了，再小一点")
        else:
            print(f"\n🎉 对了！答案就是 {answer}，你用了 {times} 次")
            break

    # 3. 评级
    if times <= 5:
        print("⭐ 神算子！")
    elif times <= 8:
        print("⭐ 不错哦")
    else:
        print("⭐ 继续加油")


if __name__ == "__main__":
    main()
