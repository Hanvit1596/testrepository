import random
def get_random(maximum=100):
    return random.randint(1, maximum)

x = 1

while True:
    y = 0
    y = int(input("몇번 진행하시겠습니까? "))
    if y >= 4:
         y = 0
         print("1~3사이의 숫자를 입력해 주세요.")
         continue
   
    for t in range(y):
        if x == 32:
            print("당신이 지셨습니다.")
            x += 1
            break
        print(x)
        x += 1
    if x == 32:
            print("당신이 지셨습니다.")
            break
    print("컴퓨터의 턴")
    count = 0
    z = get_random(100)
    if z >= 0 and z <= 31:
        count = 3
    elif z >= 30 and z <= 61:
        count = 2
    else:
        count = 1
    for t in range(count):
        if x == 32:
            print("당신의 승리입니다.")
            x += 1
            break
        print(x)
        x += 1
    if x == 32:
            print("당신의 승리입니다.")
            break
