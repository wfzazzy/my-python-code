import random
answer = random.randint(1, 100)
guess_times = 7
T = guess_times
while T > 0:
    guess = int(input("请输入你猜的数："))
    if guess == answer:
        print("恭喜，猜对了")
        break
    else:
        if guess > answer:
            T -=1
            print(f"大了,你还有{T}次机会")
            
        else:
            T -=1
            print(f"小了,你还有{T}次机会")
if T == 0:
    print(f"游戏结束正确答案是{answer}")          
             