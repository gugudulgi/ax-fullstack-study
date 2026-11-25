import random

# 1. 컴퓨터가 서로 다른 숫자 3개를 고른다 (0~9 중에서)
answer = random.sample(range(10), 3)

print("=== 숫자야구 게임 ===")
print("서로 다른 숫자 3개를 맞혀 보세요! (예: 123)")
print("숫자와 자리가 모두 맞으면 스트라이크, 숫자만 맞으면 볼이에요.\n")

tries = 0  # 시도 횟수

while True:
    guess = input("숫자 3개 입력: ")

    # 2. 입력이 올바른지 확인한다
    if len(guess) != 3 or not guess.isdigit():
        print("숫자 3개를 입력해 주세요.\n")
        continue
    if len(set(guess)) != 3:
        print("서로 다른 숫자를 입력해 주세요.\n")
        continue

    tries += 1
    guess = [int(ch) for ch in guess]  # "123" -> [1, 2, 3]

    # 3. 스트라이크와 볼을 센다
    strike = 0
    ball = 0
    for i in range(3):
        if guess[i] == answer[i]:
            strike += 1          # 숫자와 자리가 모두 같음
        elif guess[i] in answer:
            ball += 1            # 숫자는 있는데 자리가 다름

    # 4. 결과를 알려준다
    if strike == 3:
        print(f"3 스트라이크! 정답입니다. {tries}번 만에 맞혔어요!")
        break
    elif strike == 0 and ball == 0:
        print("아웃! (맞는 숫자가 하나도 없어요)\n")
    else:
        print(f"{strike} 스트라이크, {ball} 볼\n")