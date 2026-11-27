class Dog:

    def __init__(self, name, age):                  #초기에 실행되는 최초 실행 함수 self라는 매개변수를 받으면서 
        self.name = name
        self.age = age      #클래스 안에 있는 네임과 에이지가 다른 함수에서도 쓸 수 있다

    def bark(self):
        print(f"{self.name}: 멍멍!")

    def introduce(self):
        print(f"제 이름은 {self.name}, {self.age}살 입니다.")

dog1 = Dog("초코", 3)
dog2 = Dog("보리", 5)

dog1.bark()
dog1.introduce()

dog2.bark()
dog2.introduce()