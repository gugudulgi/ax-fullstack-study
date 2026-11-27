class Student:                                            #클래스 Student를 정의
    def __init__(self, name, score):                      #초기에 자동으로 실행되는 메서드
        self.name = name                                  #name 값을 설정
        self.score = score                                #score 값을 설정

    @property                                             # property 값을 꺼내주는 메서드
    def score(self):                                      #score라는 메서드를 새로 정의 #getter
        return self.__score                             #self.__score 점수를 돌려줌 '__'는 숨기는 것 의미.

    @score.setter                                       #setter값을 바꿔주는 메서드 스코어의 값을 바꿔줌  #setter
    def score(self, value):                             #score라는 메서드를 value를 넣어 새로 정의.
        if value < 0 or value > 100:                    #만약 value가 0 보다 작거나 value가 100보다 크면
            print("점수는 0~100 사이만 가능합니다.")        #"점수는 0~100 사이만 가능합니다."를 출력한다
            return                                      #함수를 바로 끝냄.
        self.__score = value                            #self.__score는 value다 로 다시 정의

    def introduce(self):                                      #introduce에 메서드를 새로 정의.
        print(f"{self.name} 학생, 점수는 {self.score}점입니다.")    #"{self.name} 학생, 점수는 {self.score}점입니다."출력


class ClassLeader(Student):                                  #클래스 ClassLeader를 정의. 클래스 student를 전부 상속받음.
    def introduce(self):                                        #인트로듀스를 다시 같은 이름으로 정의해서 반장이 출력되게 함(오버라이딩)
        print(f"반장 {self.name}, 점수는 {self.score}점입니다.")    #"반장 {self.name}, 점수는 {self.score}점입니다."출력


s1 = Student("민수", 85)                #s1에 민수, 점수를 넣음
s2 = ClassLeader("지영", 92)            #s2에 지영, 점수를 넣음

s1.introduce()                          #민수 학생, 점수는 85점입니다. 출력
s2.introduce()                          #반장 지영, 점수는 92점입니다. 출력

s1.score = 120                          #민수의 점수를 120으로 바꾸려고 시도함. 캡슐화로 "점수는 0~100 사이만 가능합니다." 출력됨
s1.score = 90                           #민수의 점수를 90으로 다시 정의
print("변경 후 점수:", s1.score)          #변경 후 점수를 출력함.(최종 바뀐 점수인 90이 출력됨)