data = """김대훈, 85, 90, 78
김재철, 92, 88,
박지은
이우정, 70, 65, 80
한성주, 100, 98, 98"""

def parse_line(line): #포맷을 바꾼다.
    parts = line.split(",") #","단위로 쪼개겠다
    name = parts[0] #첫번째 요소는 이름으로 쓰겠다
    scores = [int(s) for s in  parts[1:] if s.strip()] #나머지는 정수로 쓰겠다,반복문이 들어있는 리스트형태로 감싸여있음
    return {"name": name, "scores": scores}

def average(scores):
    if not scores:          #if scores == False:로 써도 됨. not이 False의미로 쓰임. None은 리스트 자체가 없는거임.
        return 0
    return sum(scores) / len(scores) #리스트를 썸으로 감싸면 합이 나오고 그걸 길이로 나누면 평균이 나옴

def get_grade(avg):
    if avg >= 90:
        grade = "A"
    elif avg >= 80:
        grade = "B"
    elif avg >= 70:
        grade = "C"
    else:
        grade = "F"
    return grade

def build_report(students):
    report = [] #변수를 리스트형태로 선언함
    for s in students:
        avg = average(s["scores"])
        report.append({"name": s["name"], "avg":avg,
                       "grade": get_grade(avg)}) #딕셔너리형태로 만듦
    return report

def print_report(report):
    report.sort(key=lambda r: r["avg"], reverse=True) #평균을 기준으로 정렬(sort)을 함
    for rank, r in enumerate(report, start=1):
        print(f"{rank}등 {r['name']:4} 평균 {r['avg']:.1f} 등급" + r['grade']) #<-포메팅 형태로 출력된다
    best = report[0]
    print("최고점:", best['name'])

students = [parse_line(line) for line in data.split("\n")]
report = build_report(students)
print_report(report)