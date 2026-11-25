# order.py - 주문 담당
# 메뉴 정보는 menu.py에서 가져옵니다. (여기서 메뉴를 다시 만들지 않음)

import menu
import others


class Order:
    '''장바구니: {메뉴코드: 수량} 형태로 저장'''

    def __init__(self):
        self.items = {}

    def add_item(self, code, quantity=1):
        '''메뉴 추가. 성공하면 True'''
        if not menu.is_valid_menu(code) or quantity <= 0:
            return False
        code = code.strip().upper()
        self.items[code] = self.items.get(code, 0) + quantity
        return True

    def remove_item(self, code, quantity=None):
        '''메뉴 빼기. quantity가 없거나 담긴 수량 이상이면 그 메뉴 전부 빼기'''
        code = code.strip().upper()
        if code not in self.items:
            return False
        if quantity is None or quantity >= self.items[code]:
            del self.items[code]
        else:
            self.items[code] -= quantity
        return True

    def clear(self):
        self.items.clear()

    def is_empty(self):
        return len(self.items) == 0

    def get_total(self):
        '''총 결제 금액'''
        return sum(menu.get_menu_price(code) * qty for code, qty in self.items.items())

    def show_order(self):
        '''주문내역 출력'''
        print('-' * 30)
        print('          [ 장바구니 ]')
        print('-' * 30)
        if self.is_empty():
            print('  담긴 메뉴가 없습니다.')
        for code, qty in self.items.items():
            name = menu.get_menu_name(code)
            subtotal = menu.get_menu_price(code) * qty
            print(f' {code}. {name:<10} x{qty:<3} {subtotal:>7,}원')
        print('-' * 30)
        print(f' 합계 {self.get_total():>21,}원')
        print('-' * 30)


def ask_number(prompt, default):
    '''숫자 입력받기. Enter만 누르면 default, 잘못 입력하면 None'''
    text = input(prompt).strip()
    if text == '':
        return default
    if text.isdigit() and int(text) > 0:
        return int(text)
    return None


def take_order():
    '''손님에게 주문을 받아서 Order를 돌려준다. 취소하면 None'''
    order = Order()
    message = ''   # 화면 맨 아래에 보여줄 안내 문구

    while True:
        # 매번 화면을 새로 그려서 메뉴판과 장바구니가 항상 한 화면에 보이게
        others.clear_screen()
        menu.show_menu()
        order.show_order()
        print(' 메뉴 담기: 메뉴 코드(A~D)')
        print(' -: 메뉴 빼기   R: 전체 비우기')
        print(' 0: 주문 완료   X: 주문 취소')
        if message:
            print(f'\n▶ {message}')
            message = ''
        choice = input('\n입력 >> ').strip().upper()

        if choice == '0':
            if order.is_empty():
                message = '메뉴를 하나 이상 골라주세요.'
                continue
            return order

        if choice == 'X':
            return None

        if choice == 'R':
            order.clear()
            message = '장바구니를 비웠습니다.'
            continue

        if choice == '-':
            if order.is_empty():
                message = '장바구니가 비어 있습니다.'
                continue
            code = input('뺄 메뉴 코드 >> ').strip().upper()
            if code not in order.items:
                message = '장바구니에 없는 메뉴입니다.'
                continue
            name = menu.get_menu_name(code)
            now = order.items[code]
            qty = ask_number(f'{name} 몇 개 뺄까요? (지금 {now}개, Enter = 전부) >> ', now)
            if qty is None:
                message = '수량은 1 이상의 숫자로 입력해주세요.'
                continue
            order.remove_item(code, qty)
            if qty >= now:
                message = f'{name} {now}개 전부 뺐습니다.'
            else:
                message = f'{name} {qty}개 뺐습니다. (남은 수량 {now - qty}개)'
            continue

        if not menu.is_valid_menu(choice):
            message = '없는 메뉴입니다. 다시 입력해주세요.'
            continue

        name = menu.get_menu_name(choice)
        qty = ask_number(f'{name} 수량 (Enter = 1) >> ', 1)
        if qty is None:
            message = '수량은 1 이상의 숫자로 입력해주세요.'
            continue
        order.add_item(choice, qty)
        message = f'{name} {qty}개 담았습니다.'


# 이 파일만 따로 실행했을 때 테스트용
if __name__ == '__main__':
    o = Order()
    o.add_item('a', 3)
    o.add_item('C')
    o.remove_item('a', 2)
    o.show_order()     # 아메리카노 x1, 치즈케이크 x1 = 5,400원