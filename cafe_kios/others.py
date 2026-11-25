# others.py - 기타 기능 담당
# 인사, 매장/포장 선택, 주문번호, 직원 호출, 영수증, 마지막 인사

import os
import random
import menu

# ── 가게 기본 정보 ──────────────────────────────
CAFE_NAME = '콩나물 카페'
OPEN_TIME = '09:00'
CLOSE_TIME = '21:00'


def clear_screen():
    '''화면 지우기 (윈도우: cls / 맥·리눅스: clear)'''
    os.system('cls' if os.name == 'nt' else 'clear')


def welcome():
    '''첫 화면 인사'''
    print('=' * 30)
    print(f'  ☕ {CAFE_NAME}에 오신 걸 환영합니다!')
    print(f'  영업시간: {OPEN_TIME} ~ {CLOSE_TIME}')
    print('=' * 30)


def choose_dine_option():
    '''매장 / 포장 선택 (9: 직원 호출)'''
    while True:
        answer = input('1. 매장에서 먹기  2. 포장하기  9. 직원 호출  → 번호 입력: ').strip()
        if answer == '1':
            return '매장'
        elif answer == '2':
            return '포장'
        elif answer == '9':
            call_staff()
        else:
            print('1 또는 2를 입력해 주세요.')


def make_order_number():
    '''주문 번호 만들기 (100~999)'''
    return random.randint(100, 999)


def call_staff():
    '''직원 호출'''
    print('🔔 콩나물팀 직원을 호출했습니다. 잠시만 기다려 주세요.')


def print_receipt(order, pay_info, place, order_number):
    '''영수증 출력'''
    print('\n' + '=' * 35)
    print(f'       {CAFE_NAME} 영수증')
    print('=' * 35)
    print(f' 주문번호: {order_number}    ({place})')
    print('-' * 35)
    for code, qty in order.items.items():
        name = menu.get_menu_name(code)
        price = menu.get_menu_price(code)
        print(f' {name:<10} {price:>6,}원 x{qty:<2} {price * qty:>8,}원')
    print('-' * 35)
    print(f' 총 결제 금액 {order.get_total():>20,}원')
    print(f' 결제 수단   {pay_info["method"]:>21}')
    if pay_info['method'] == '현금':
        print(f' 받은 금액   {pay_info["paid"]:>20,}원')
        print(f' 거스름돈    {pay_info["change"]:>20,}원')
    print('=' * 35)


def goodbye(order_number):
    '''마지막 인사'''
    print(f'\n주문번호 [{order_number}]번을 불러드리면 받아 가세요.')
    print(f'{CAFE_NAME}를 이용해 주셔서 감사합니다! 👋\n')


# 이 파일만 따로 실행했을 때 테스트용
if __name__ == '__main__':
    welcome()
    place = choose_dine_option()
    print(f'선택: {place}')
    goodbye(make_order_number())