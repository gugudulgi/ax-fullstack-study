# menu.py - 메뉴판 담당
# 메뉴 정보는 이 파일에만 있습니다. (다른 파일은 여기서 가져다 씀)

# 메뉴 이름 (키: 메뉴 코드)
menu_list = {
    'A': '아메리카노',
    'B': '라떼',
    'C': '치즈케이크',
    'D': '아이스크림'
}

# 메뉴 가격 (menu_list와 같은 키 사용)
price_list = {
    'A': 1900,
    'B': 3000,
    'C': 3500,
    'D': 4000
}


def is_valid_menu(code):
    '''입력한 메뉴 코드가 있는지 확인한다. (소문자도 허용)'''
    return code.strip().upper() in menu_list


def get_menu_name(code):
    '''메뉴 코드로 메뉴 이름을 돌려준다. 없으면 None.'''
    return menu_list.get(code.strip().upper())


def get_menu_price(code):
    '''메뉴 코드로 가격을 돌려준다. 없으면 None.'''
    return price_list.get(code.strip().upper())


def show_menu():
    '''메뉴판을 화면에 출력한다.'''
    print('=' * 30)
    print('          [ 메 뉴 판 ]')
    print('=' * 30)
    for code in menu_list:
        print(f' {code}. {menu_list[code]:<10} {price_list[code]:>6,}원')
    print('=' * 30)


# 이 파일만 따로 실행했을 때 테스트용
if __name__ == '__main__':
    show_menu()
    print(is_valid_menu('a'))      # True
    print(get_menu_name('B'))      # 라떼
    print(get_menu_price('c'))     # 3500
    print(get_menu_name('Z'))      # None