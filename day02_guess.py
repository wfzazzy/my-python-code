import random
answer = random.randint(1, 100)
guess_times = 7
while guess_times > 0:
   
    try:
        guess = int(input("请输入你猜的数："))
    except ValueError:
        print("这不是整数，请重新输入")
        continue

    if not 1 <= guess <= 100:
        print("范围是1-100，重新输入")
        continue

    if  guess == answer:
        print("恭喜，猜对了")
        break
    elif guess > answer:
        guess_times -=1
        print(f"大了,你还有{guess_times}次机会")
            
    else:
        guess_times -=1
        print(f"小了,你还有{guess_times}次机会")

if guess_times == 0:
    print(f"游戏结束正确答案是{answer}")          
             