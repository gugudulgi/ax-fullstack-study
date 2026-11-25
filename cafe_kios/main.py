# main.py - 키오스크 실행 파일
# 각 파일의 함수를 불러와서 순서대로 실행합니다.
# 실행: python main.py

import order
import payment
import others


def run_once():
    '''손님 한 명의 주문 흐름'''
    others.clear_screen()
    others.welcome()

    # 1) 매장 / 포장 선택
    place = others.choose_dine_option()

    # 2) 주문 받기 (메뉴판은 order 안에서 menu.show_menu()로 보여줌)
    my_order = order.take_order()
    if my_order is None:
        print('\n주문이 취소되었습니다.\n')
        return

    my_order.show_order()

    # 3) 결제
    pay_info = payment.pay(my_order.get_total())
    if pay_info is None:
        return

    # 4) 영수증 + 마무리
    number = others.make_order_number()
    others.print_receipt(my_order, pay_info, place, number)
    others.goodbye(number)


def main():
    while True:
        run_once()
        again = input('다음 손님 주문을 받을까요? (Enter: 계속 / q: 종료) >> ').strip().lower()
        if again == 'q':
            print('키오스크를 종료합니다.')
            break


if __name__ == '__main__':
    main()