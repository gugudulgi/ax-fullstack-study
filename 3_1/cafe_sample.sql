-- ═══════════════════════════════════════════════════════════════
-- DB 1일차 실습용 샘플 DB: 카페 (테이블 · 키 · 자료형 설명용)
--
-- [불러오는 방법 1] DB Browser for SQLite
--   File(파일) → Import(가져오기) → Database from SQL file(SQL 파일에서 데이터베이스)
--   → 이 파일 선택 → "새 DB 파일을 만들까요?" → Yes → cafe_sample.db 로 저장
--
-- [불러오는 방법 2] 이미 연 DB에 넣기
--   Execute SQL 탭에 이 파일 내용을 전부 붙여 넣고 ▶ 실행 → Write Changes
--
-- 여러 번 불러와도 됩니다. 맨 앞에서 기존 표를 지우고 처음부터 다시 만듭니다.
--
-- 표(테이블) 5개
--   categories   분류       ─┐
--   menus        메뉴        ◀┘ (메뉴는 분류 하나에 속한다)
--   customers    손님       ─┐
--   orders       주문        ◀┘ (주문은 손님 한 명이 한다)
--   order_items  주문 상세   (주문 한 건에 메뉴가 여러 줄 → orders, menus 둘 다 가리킨다)
-- ═══════════════════════════════════════════════════════════════

PRAGMA foreign_keys = ON;   -- 외래키(FK) 검사를 켠다. (SQLite는 기본이 꺼져 있다)

-- 다시 불러올 때를 위해 기존 표 지우기 (다른 표가 가리키는 표는 나중에 지운다)
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS menus;
DROP TABLE IF EXISTS categories;


-- ───────────────────────────────────────────────────────────────
-- 1) categories: 가장 단순한 표
--    설명 포인트: 표 · 열 · 행, PRIMARY KEY, UNIQUE
-- ───────────────────────────────────────────────────────────────
CREATE TABLE categories (
    id    INTEGER PRIMARY KEY,      -- PK(기본키): 행마다 다른 고유 번호. 학번 같은 것
    code  TEXT    NOT NULL UNIQUE,  -- UNIQUE: 같은 코드가 두 번 들어갈 수 없다
    name  TEXT    NOT NULL          -- NOT NULL: 빈칸 금지
);

INSERT INTO categories (id, code, name) VALUES
    (1, 'coffee',  '커피'),
    (2, 'tea',     '차'),
    (3, 'ade',     '에이드'),
    (4, 'dessert', '디저트');


-- ───────────────────────────────────────────────────────────────
-- 2) menus: 자료형 5가지가 모두 들어 있는 표
--    설명 포인트: INTEGER · REAL · TEXT · BLOB · NULL, DEFAULT, CHECK, FK
-- ───────────────────────────────────────────────────────────────
CREATE TABLE menus (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,   -- AUTOINCREMENT: 번호를 안 넣으면 자동으로 1, 2, 3...
    category_id INTEGER NOT NULL
                REFERENCES categories(id),           -- FK(외래키): categories 표의 id를 가리킨다
    name        TEXT    NOT NULL UNIQUE,             -- TEXT: 글자
    price       INTEGER NOT NULL CHECK (price > 0),  -- INTEGER: 정수 / CHECK: 0원 이하는 막는다
    calories    REAL,                                -- REAL: 소수 (예: 10.5 kcal). 비워 두면 NULL
    is_sold_out INTEGER NOT NULL DEFAULT 0
                CHECK (is_sold_out IN (0, 1)),       -- 참/거짓은 0과 1로 저장. DEFAULT: 안 넣으면 0
    image       BLOB,                                -- BLOB: 사진 같은 바이트 덩어리 (여기선 짧은 예시 값)
    description TEXT                                 -- 설명이 없는 메뉴는 NULL(값 없음)
);

INSERT INTO menus (category_id, name, price, calories, is_sold_out, image, description) VALUES
    (1, '아메리카노',   4000, 10.0,  0, X'89504E47', '진하고 깔끔한 기본 커피'),
    (1, '카페라떼',     4500, 180.5, 0, X'89504E47', '에스프레소에 우유를 더한 커피'),
    (1, '바닐라라떼',   5000, 250.0, 1, NULL,        '바닐라 시럽이 들어간 달콤한 라떼'),
    (1, '카페모카',     5000, 290.3, 0, NULL,        NULL),
    (1, '에스프레소',   3500, 5.0,   0, NULL,        '작은 잔에 담긴 진한 커피'),
    (2, '얼그레이',     4000, 0.0,   0, NULL,        '향긋한 홍차'),
    (2, '캐모마일',     4000, 0.0,   0, NULL,        NULL),
    (2, '유자차',       4500, 120.0, 0, NULL,        '따뜻한 유자차'),
    (3, '레몬에이드',   5000, 150.0, 0, NULL,        '상큼한 레몬 탄산 음료'),
    (3, '자몽에이드',   5500, 160.0, 1, NULL,        NULL),
    (4, '치즈케이크',   6000, 320.0, 0, X'89504E47', '부드러운 뉴욕 치즈케이크'),
    (4, '초코쿠키',     2500, 210.7, 0, NULL,        NULL);

-- is_sold_out을 안 넣으면? → DEFAULT 0이 자동으로 들어간다
INSERT INTO menus (category_id, name, price) VALUES (4, '마들렌', 3000);


-- ───────────────────────────────────────────────────────────────
-- 3) customers: NULL과 UNIQUE를 보기 좋은 표
--    설명 포인트: 날짜는 TEXT로 저장, 선택 항목은 NULL 허용
-- ───────────────────────────────────────────────────────────────
CREATE TABLE customers (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    name       TEXT    NOT NULL,
    email      TEXT    NOT NULL UNIQUE,         -- 이메일은 사람마다 달라야 한다
    phone      TEXT,                            -- 전화번호는 선택 → NULL 허용. 010으로 시작하는 0이 사라지지 않게 TEXT
    point      INTEGER NOT NULL DEFAULT 0,      -- 적립 포인트
    joined_at  TEXT    NOT NULL                 -- 날짜: SQLite엔 날짜 자료형이 없어 'YYYY-MM-DD' 글자로 저장
);

INSERT INTO customers (name, email, phone, point, joined_at) VALUES
    ('김민수', 'minsu@example.com',   '010-1111-2222', 1200, '2026-01-15'),
    ('이지영', 'jiyoung@example.com', NULL,            300,  '2026-03-02'),
    ('박현우', 'hyunwoo@example.com', '010-3333-4444', 0,    '2026-06-20'),
    ('최서연', 'seoyeon@example.com', '010-5555-6666', 5400, '2026-09-11'),
    ('정우진', 'woojin@example.com',  NULL,            800,  '2026-11-30');


-- ───────────────────────────────────────────────────────────────
-- 4) orders: 손님 한 명 → 주문 여러 건 (1:N 관계)
--    설명 포인트: FK, CHECK로 정해진 값만 허용
-- ───────────────────────────────────────────────────────────────
CREATE TABLE orders (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL REFERENCES customers(id),   -- FK: 어느 손님의 주문인지
    status      TEXT    NOT NULL DEFAULT 'RECEIVED'
                CHECK (status IN ('RECEIVED', 'PREPARING', 'DONE', 'CANCELED')),
    ordered_at  TEXT    NOT NULL                              -- 날짜+시간: 'YYYY-MM-DD HH:MM:SS'
);

INSERT INTO orders (customer_id, status, ordered_at) VALUES
    (1, 'DONE',      '2026-12-01 09:05:00'),
    (1, 'DONE',      '2026-12-01 13:20:00'),
    (2, 'PREPARING', '2026-12-01 13:25:00'),
    (3, 'RECEIVED',  '2026-12-01 13:30:00'),
    (4, 'CANCELED',  '2026-12-01 10:10:00'),
    (4, 'DONE',      '2026-12-01 11:45:00');


-- ───────────────────────────────────────────────────────────────
-- 5) order_items: 주문 한 건에 메뉴 여러 줄
--    설명 포인트: FK 2개, 복합 기본키(두 열을 합쳐서 PK)
-- ───────────────────────────────────────────────────────────────
CREATE TABLE order_items (
    order_id   INTEGER NOT NULL REFERENCES orders(id),
    menu_id    INTEGER NOT NULL REFERENCES menus(id),
    quantity   INTEGER NOT NULL CHECK (quantity BETWEEN 1 AND 20),
    unit_price INTEGER NOT NULL,                 -- 주문 당시 가격 (나중에 메뉴 가격이 바뀌어도 기록은 그대로)
    PRIMARY KEY (order_id, menu_id)              -- 복합 PK: "같은 주문에 같은 메뉴"는 한 줄만
);

INSERT INTO order_items (order_id, menu_id, quantity, unit_price) VALUES
    (1, 1,  2, 4000),   -- 1번 주문: 아메리카노 2잔
    (1, 11, 1, 6000),   --           치즈케이크 1개
    (2, 2,  1, 4500),
    (3, 6,  2, 4000),
    (3, 12, 3, 2500),
    (4, 9,  1, 5000),
    (5, 4,  1, 5000),
    (6, 1,  1, 4000),
    (6, 8,  1, 4500);


-- ═══════════════════════════════════════════════════════════════
-- 불러오기 끝. 아래는 수업 중 Execute SQL 탭에서 하나씩 실행해 보는 예시입니다.
-- (주석이라 불러올 때는 실행되지 않습니다. 앞의 -- 를 지우고 실행하세요.)
--
-- [표 · 행 · 열]
-- SELECT * FROM menus;                                   -- 행 13개, 열 8개
-- SELECT name, price FROM menus;                          -- 원하는 열만
--
-- [자료형 확인] typeof(): 값이 실제로 어떤 자료형인지
-- SELECT name, typeof(price), typeof(calories), typeof(image), typeof(description) FROM menus;
--
-- [NULL] 값이 없는 칸은 = 가 아니라 IS NULL 로 찾는다
-- SELECT name, phone FROM customers WHERE phone IS NULL;
--
-- [DEFAULT] 마들렌은 is_sold_out을 안 넣었는데 0이 들어가 있다
-- SELECT name, is_sold_out FROM menus WHERE name = '마들렌';
--
-- [PK · UNIQUE · NOT NULL · CHECK 위반] 한 줄씩 실행해서 에러 메시지 읽기
-- INSERT INTO categories (id, code, name) VALUES (1, 'juice', '주스');        -- PK 중복 (에러 문구는 UNIQUE ... categories.id 로 나온다)
-- INSERT INTO customers (name, email, joined_at) VALUES ('홍길동', 'minsu@example.com', '2026-12-01');  -- UNIQUE
-- INSERT INTO menus (category_id, price) VALUES (1, 3000);                    -- NOT NULL (name 없음)
-- INSERT INTO menus (category_id, name, price) VALUES (1, '공짜커피', 0);       -- CHECK (price > 0)
-- INSERT INTO orders (customer_id, status, ordered_at) VALUES (1, 'LOST', '2026-12-01 14:00:00');  -- CHECK
--
-- [FK] 없는 분류(99번)에 메뉴를 넣으면 막힌다 / 메뉴가 있는 분류는 지울 수 없다
-- INSERT INTO menus (category_id, name, price) VALUES (99, '수상한메뉴', 1000);  -- FOREIGN KEY constraint failed
-- DELETE FROM categories WHERE id = 1;                                        -- FOREIGN KEY constraint failed
--
-- [맛보기: 2일차 JOIN] 메뉴 이름 옆에 분류 이름 붙이기
-- SELECT m.name, c.name AS 분류, m.price
-- FROM menus m JOIN categories c ON m.category_id = c.id;
-- ═══════════════════════════════════════════════════════════════