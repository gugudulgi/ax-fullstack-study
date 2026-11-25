# payment.py - 결제 담당
# main.py에서 pay(총금액)을 부르면 결제가 진행됩니다.
# 성공하면 결제 정보(dict), 취소하면 None을 돌려줍니다.
#   예) {'method': '현금', 'paid': 10000, 'change': 2700}


def show_bill(total):
    '''결제할 금액을 보여주는 함수'''
    print('\n' + '=' * 30)
    print('         결제 금액')
    print('=' * 30)
    print(f'  총 결제 금액: {total:,}원')
    print('=' * 30)


def choose_method():
    '''결제 방법 고르기 (1: 카드, 2: 현금, 0: 취소)'''
    while True:
        print('\n결제 방법을 선택해주세요.')
        print('  1. 카드')
        print('  2. 현금')
        print('  0. 결제 취소')
        choice = input('번호 입력 >> ').strip()
        if choice in ('0', '1', '2'):
            return choice
        print('0, 1, 2 중에서 골라주세요.')


def pay_by_card(total):
    '''카드 결제'''
    print('\n카드를 투입구에 꽂아주세요...')
    input('(카드를 꽂았다면 Enter를 누르세요) ')
    print(f'{total:,}원 카드 결제가 완료되었습니다.')
    return {'method': '카드', 'paid': total, 'change': 0}


def pay_by_cash(total):
    '''현금 결제 - 모자라면 더 넣게 하고, 남으면 거스름돈 계산'''
    paid = 0  # 지금까지 넣은 돈

    while paid < total:
        remain = total - paid
        money = input(f'\n넣을 금액을 입력하세요 (남은 금액 {remain:,}원, 취소는 0) >> ').strip()

        if not money.isdigit():
            print('숫자만 입력해주세요.')
            continue

        money = int(money)
        if money == 0:  # 취소
            if paid > 0:
                print(f'넣으신 {paid:,}원을 돌려드립니다.')
            return None

        paid += money

    change = paid - total
    print(f'\n현금 결제 완료 (받은 금액 {paid:,}원)')
    if change > 0:
        print(f'거스름돈 {change:,}원을 받아가세요.')
    return {'method': '현금', 'paid': paid, 'change': change}


def pay(total):
    '''결제 전체 흐름 - main.py에서 이 함수만 부르면 됩니다'''
    if total <= 0:
        print('주문 내역이 없어서 결제할 금액이 없습니다.')
        return None

    show_bill(total)
    method = choose_method()

    if method == '1':
        result = pay_by_card(total)
    elif method == '2':
        result = pay_by_cash(total)
    else:
        result = None

    if result:
        print('\n결제가 완료되었습니다.')
    else:
        print('\n결제가 취소되었습니다.')
    return result


# 이 파일만 따로 실행했을 때 테스트용
if __name__ == '__main__':
    print(pay(5400))