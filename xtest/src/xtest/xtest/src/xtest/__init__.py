import random
def get_random(maximum=1000):
    return random.randint(1, maximum)

x = get_random(1000)
y = 5
while True:
    print("남은 횟수: ",y)
    if y == 0:
        print("횟수를 모두 소모하였습니다.")
        print("x는 ",(x),"이였습니다.")
        break
    z = int(input("입력 숫자: "))
    if z == x:
        print("정답입니다.")
        break
    elif z>= x:
        print("down")
    elif z<= x:
        print("up")
    y -= 1