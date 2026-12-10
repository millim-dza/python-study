import random

secret = random.randint(1, 100)
count = 0

while True:
    guess = input("猜一个 1-100 的数字：")
    guess = int(guess)
    count = count + 1

    if guess > secret:
        print("大了")
    elif guess < secret:
        print("小了")
    else:
        print("猜对了！你一共猜了", count, "次")
        break