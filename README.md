# Python Quiz Game

## 1. 프로젝트 소개

이 프로젝트는 Python으로 만든 콘솔 기반 퀴즈 게임입니다.

사용자는 터미널에서 퀴즈를 풀 수 있고, 직접 새로운 퀴즈를 추가할 수 있으며, 퀴즈 데이터와 최고 점수는 JSON 파일에 저장되어 프로그램을 종료한 후에도 유지됩니다.

또한 Git과 GitHub를 사용하여 프로젝트 버전 관리를 수행하고, 브랜치 생성, 커밋, 병합, 푸시 등의 Git 명령어를 실습하는 것을 목표로 합니다.

---

## 2. 프로젝트 목표

이 프로젝트의 주요 목표는 다음과 같습니다.

- Python 클래스와 객체 사용하기
- 여러 파일로 코드를 나누어 관리하기
- 콘솔 입력과 출력 처리하기
- JSON 파일을 이용해 데이터 저장 및 불러오기
- Git 명령어를 사용해 프로젝트 버전 관리하기
- GitHub 원격 저장소에 프로젝트 업로드하기

---

## 3. 주요 기능

### 퀴즈 게임 기능

- 퀴즈 문제 출력
- 객관식 선택지 출력
- 사용자 정답 입력
- 정답 여부 확인
- 점수 계산
- 최고 점수 저장
- 퀴즈 직접 추가
- 퀴즈 목록 확인
- JSON 파일을 이용한 데이터 저장 및 불러오기

### Git 미션 기능

프로젝트 진행 중 다음 Git 명령어를 사용했습니다.

- `git init`
- `git add`
- `git commit`
- `git push`
- `git pull`
- `git checkout`
- `git clone`

---

## 4. 파일 구조

```text
E1-2-Mission-1/
│
├── main.py
├── quiz.py
├── quiz_game.py
├── state.json
├── README.md
└── .gitignore
```

---

## 5. 파일별 역할

### `main.py`

프로그램의 시작점입니다.

작성 코드
```bash
from quiz_game import QuizGame


def main():
    game = QuizGame()
    game.load_data()
    game.run()


if __name__ == "__main__":
    main()
```

사용자가 터미널에서 아래 명령어를 입력하면 `main.py`가 실행됩니다.

<img width="681" height="239" alt="image" src="https://github.com/user-attachments/assets/0085fb17-693b-49ef-84ed-9ca40af752bb" />


`main.py`는 `QuizGame` 객체를 생성하고, 저장된 데이터를 불러온 뒤 게임을 실행합니다.

```bash
if __name__ == "__main__":
    main()
```

 이 파일이 직접 실행될 때만 main() 함수를 실행하라는 뜻
 "__main__" : 파이썬에서 프로그램의 시작점으로 실행된 파일에 붙는 특별한 이름
 

주요 역할:

- 프로그램 실행 시작
- `QuizGame` 객체 생성
- 데이터 불러오기
- 게임 메뉴 실행

---

### `quiz.py`

퀴즈 한 문제를 표현하는 파일입니다.

이 파일에는 `Quiz` 클래스가 들어 있으며, 하나의 퀴즈 문제가 가져야 할 정보를 관리합니다.

작성 코드

```text
class Quiz:
    def __init__(self, question, choices, answer): # 매개변수
        if not isinstance(question, str) or question.strip() == "":
            raise ValueError("문제는 비어 있을 수 없습니다.")

        if not isinstance(choices, list) or len(choices) != 4:
            raise ValueError("선택지는 반드시 4개여야 합니다.")

        if not isinstance(answer, int) or answer < 1 or answer > 4:
            raise ValueError("정답 번호는 1~4 사이여야 합니다.")

        self.question = question
        self.choices = choices
        self.answer = answer

    def display(self, number):
        print(f"\n문제 {number}. {self.question}")

        for index, choice in enumerate(self.choices, start=1):
            print(f"{index}. {choice}")

    def check_answer(self, user_answer):
        return user_answer == self.answer

    def to_dict(self):
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["question"],
            data["choices"],
            data["answer"]
        )
```

주요 역할:

- 문제 내용 저장
- 선택지 저장
- 정답 번호 저장
<img width="507" height="237" alt="image" src="https://github.com/user-attachments/assets/943934ae-2183-4acd-a7c8-ec2695aba7ee" />

- 문제 출력
- 정답 확인
<img width="520" height="187" alt="image" src="https://github.com/user-attachments/assets/339cfa01-8174-4f0d-815d-27ce80fc5d8d" />
<img width="536" height="197" alt="image" src="https://github.com/user-attachments/assets/699791ce-8d3d-45d0-9ce1-9bd277a6b379" />

- JSON 저장을 위한 딕셔너리 변환

추가 개념:
- 딕셔너리(dict) : 데이터를 **키(Key)와 값(Value)**의 쌍으로 저장하는 자료형 (예: {"name": "철수", "age": 20})
- to_dict(self)가 인스턴스 메서드인 이유 : 이미 만들어진 개별 퀴즈 객체의 정보를 딕셔너리로 바꾸는 것
- from_dict(cls, data)가 클래스 메서드인 이유 : from_dict를 호출하는 시점에는 아직 퀴즈 객체가 만들어지기 전이기 때문에 딕셔너리 데이터를 가지고 객체를 만들기 위해 클래스 사용

---

### `quiz_game.py`

퀴즈 게임 전체를 관리하는 파일입니다.

이 파일에는 `QuizGame` 클래스가 들어 있으며, 여러 개의 퀴즈를 관리하고 게임의 전체 흐름을 담당합니다.

작성 코드

- 초기 설정
```text
import json
import os # 파일 존재 확인
from quiz import Quiz
```

- QuizGame 클래스 생성 및 자동 초기화
```text
class QuizGame:
    def __init__(self):
        self.quizzes = []
        self.best_score = None
        self.best_total = 0

        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.state_path = os.path.join(base_dir, "state.json")
```
__file__ : 지금 실행 중인 이 코드 파일의 경로

os.path.abspat : 절대 경로

os.path.dirname : 폴더 이름

⇒ 현재 실행 중인 파이썬 파일이 들어있는 폴더의 전체 주소

     ex) C:\Project

os.path.join(A, B): A라는 폴더 경로와 B라는 파일 이름을 합쳐서 하나의 완성된 경로로 만듦

⇒ C:\Project\state.json

- 디폴트 퀴즈 생성
```text
def create_default_quizzes(self):
        return [
            Quiz(
                "다음 중 KS D 3867의 소재가 아닌 것은?",
                ["SCM440", "SM45C", "SNCM220", "SNCM420"],
                2
            ),
            Quiz(
                "다음 중 열처리 공정의 종류가 아닌 것은?",
                ["QT", "MT", "고주파", "침탄"],
                2
            ),
            Quiz(
                "다음 중 KS M 5550 No.17875의 색상인 것은?",
                ["검은색", "노란색", "흰색", "녹색"],
                3
            ),
            Quiz(
                "다음 중 인산염 피막의 처리 방벙에 대해 기술 된 규격은?",
                ["KS D 8352", "KS D 3607", "KS M 5550", "KDS 0115-0017"],
                1
            ),
            Quiz(
                "다음 중 KS D 3752 SM45C 소재에서 규정되지 않은 화학원소는?",
                ["C", "Si", "Mn", "Mo"],
                4
            )
        ]
```

- 메뉴 출력
```text
def show_menu(self):
        print("\n===== 퀴즈 게임 =====")
        print("1. 퀴즈 풀기")
        print("2. 퀴즈 추가")
        print("3. 퀴즈 목록 보기")
        print("4. 최고 점수 확인")
        print("5. 저장 후 종료")
```

<img width="319" height="196" alt="image" src="https://github.com/user-attachments/assets/4887305a-1bd7-4f34-874f-9a1d1dd0989e" />


- 숫자 입력 검증
```text
def input_number(self, message, min_value, max_value):
        while True:
            value = input(message).strip()

            if value == "":
                print("빈 입력은 사용할 수 없습니다.")
                continue

            try:
                number = int(value)
            except ValueError:
                print("숫자를 입력해야 합니다.")
                continue

            if number < min_value or number > max_value:
                print(f"{min_value}부터 {max_value} 사이의 숫자를 입력하세요.")
                continue

            return number
```

<img width="375" height="191" alt="image" src="https://github.com/user-attachments/assets/7f3404ae-242e-45d1-b5ef-9203a0ab07e2" />


try-except

int(value)는 만약 사용자가 "abc"라고 입력했는데 int("abc")를 실행하면, 파이썬은 ValueError라는 에러가 뜨며 프로그램을 즉시 강제 종료함.

int(value)를 시도하다가 에러가 발생하면, 프로그램이 멈추는 대신 except ValueError: 칸으로 이동해서, "숫자를 입력해야 합니다."라고 친절하게 알려주고 다시 입력을 받는 것.


- 문자 입력 검증
```text
def input_text(self, message):
        while True:
            value = input(message).strip()

            if value == "":
                print("빈 입력은 사용할 수 없습니다.")
                continue

            return value
```

<img width="349" height="125" alt="image" src="https://github.com/user-attachments/assets/e4dd5484-c344-4cb4-bb1e-c327e270a5d8" />


- 퀴즈 플레이 기능
```text
def play_quiz(self):
        if len(self.quizzes) == 0:
            print("등록된 퀴즈가 없습니다.")
            return

        score = 0

        print("\n===== 퀴즈 시작 =====")
        print("각 문제의 정답 번호를 1~4번 중에서 입력하세요.")

        for index, quiz in enumerate(self.quizzes, start=1):
            quiz.display(index)
            user_answer = self.input_number("정답 번호를 입력하세요: ", 1, 4)

            if quiz.check_answer(user_answer):
                print("정답입니다!")
                score += 1
            else:
                correct_text = quiz.choices[quiz.answer - 1]
                print(f"오답입니다. 정답은 {quiz.answer}번 '{correct_text}'입니다.")

        total = len(self.quizzes)

        print("\n===== 결과 =====")
        print(f"점수: {score} / {total}")

        if self.best_score is None or score > self.best_score:
            self.best_score = score
            self.best_total = total
            print("최고 점수가 갱신되었습니다!")

        self.save_data()
```
<img width="689" height="191" alt="image" src="https://github.com/user-attachments/assets/9c6bc50f-fe14-40cc-9f41-7bbb6c986352" />

<img width="740" height="193" alt="image" src="https://github.com/user-attachments/assets/ff874feb-4623-4e8a-b735-ad262d070504" />

<img width="308" height="93" alt="image" src="https://github.com/user-attachments/assets/21263ef7-8f8c-40aa-a82b-666df8ab7db5" />

- 퀴즈 추가 기능
```text
def add_quiz(self):
        print("\n===== 퀴즈 추가 =====")

        question = self.input_text("문제를 입력하세요: ")

        choices = []
        for index in range(1, 5):
            choice = self.input_text(f"선택지 {index}번을 입력하세요: ")
            choices.append(choice)

        answer = self.input_number("정답 번호를 입력하세요(1~4): ", 1, 4)

        try:
            quiz = Quiz(question, choices, answer)
            self.quizzes.append(quiz)
            self.save_data()
            print("퀴즈가 추가되었습니다.")
        except ValueError as error:
            print("퀴즈 추가에 실패했습니다.")
            print(error)
```
rangae(a, b) : a <= 출력값 < b 

<img width="509" height="219" alt="image" src="https://github.com/user-attachments/assets/32e7cdc0-4e65-4121-ac4d-9c70ab8b765c" />

- 퀴즈 목록 보기
```text
def show_quizzes(self):
        if len(self.quizzes) == 0:
            print("등록된 퀴즈가 없습니다.")
            return

        print("\n===== 퀴즈 목록 =====")

        for index, quiz in enumerate(self.quizzes, start=1):
            print(f"\n{index}. {quiz.question}")

            for choice_index, choice in enumerate(quiz.choices, start=1):
                print(f"   {choice_index}. {choice}")

            correct_text = quiz.choices[quiz.answer - 1]
            print(f"   정답: {quiz.answer}번 {correct_text}")
```

<img width="696" height="1129" alt="image" src="https://github.com/user-attachments/assets/5cb9a7f8-15b4-47d5-9865-e3ee887f8d03" />
 
퀴즈 주제 선정 이유 : 현재 업무에 기인함.
 
- 최고 점수 관리
```text
def show_best_score(self):
        print("\n===== 최고 점수 =====")

        if self.best_score is None:
            print("아직 퀴즈를 푼 기록이 없습니다.")
        else:
            print(f"최고 점수: {self.best_score} / {self.best_total}")
```

<img width="321" height="271" alt="image" src="https://github.com/user-attachments/assets/14a89dd7-7578-4ff0-b72e-70bcb8011969" />

- 데이터 저장 및 불러오기
```text
def save_data(self):
        data = {
            "quizzes": [quiz.to_dict() for quiz in self.quizzes],
            "best_score": self.best_score,
            "best_total": self.best_total
        }

        try:
            with open(self.state_path, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
        except OSError:
            print("데이터 저장 중 오류가 발생했습니다.")
```

self.quizzes 안에는 Quiz라는 클래스의 객체들이 들어있습니다. 컴퓨터는 객체 그 자체를 파일에 바로 저장할 수 없기 때문에, 각 객체를 to_dict() 메서드를 써서 딕셔너리 형태(글자 데이터)로 변환하여 리스트로 만듭니다. (리스트 컴프리헨션)

encoding="utf-8": 한글이 깨지지 않게 저장하기 위한 설정

with: 파일을 다 쓰고 나면 자동으로 닫아줌

json.dump(data, file): data라는 파이썬 딕셔너리를 file에 JSON 형식으로 써넣습니다.

ensure_ascii=False: 이게 없으면 한글이 \u1234처럼 이상하게 보입니다. 한글을 그대로 저장하라는 뜻입니다.

indent=4: 파일 내용을 들여쓰기(4칸) 해서 사람이 보기 좋게(예쁘게) 저장합니다.

<객체→딕셔너리→json>

객체는 "사용하기 편하지만 저장할 수 없고",

JSON은 "저장하기 편하지만 바로 기능을 쓸 수 없습니다."

그래서 그 중간 다리 역할로 딕셔너리를 써서 서로 변환하는 것입니다.

```text
def load_data(self):
        if not os.path.exists(self.state_path):
            print("state.json 파일이 없어 기본 퀴즈를 불러옵니다.")
            self.quizzes = self.create_default_quizzes()
            self.best_score = None
            self.best_total = 0
            self.save_data()
            return

        try:
            with open(self.state_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            quiz_data_list = data.get("quizzes", [])

            if len(quiz_data_list) == 0:
                self.quizzes = self.create_default_quizzes()
            else:
                self.quizzes = [
                    Quiz.from_dict(quiz_data)
                    for quiz_data in quiz_data_list
                ]

            self.best_score = data.get("best_score")
            self.best_total = data.get("best_total", 0)

        except (json.JSONDecodeError, KeyError, TypeError, OSError, ValueError):
            print("state.json 파일에 문제가 있어 기본 데이터로 초기화합니다.")
            self.quizzes = self.create_default_quizzes()
            self.best_score = None
            self.best_total = 0
            self.save_data()
```

data.get("quizzes", []): 딕셔너리에서 "quizzes"라는 키를 찾습니다. 만약 키가 없으면 에러를 내는 대신 빈 리스트([])를 가져옴

JSONDecodeError: 파일 내용이 엉망일 때 (글자가 깨짐)

KeyError: 필요한 데이터(예: "quizzes")가 없을 때

TypeError/ValueError: 데이터 형식이 잘못되었을 때

- 메뉴 실행
```text
    def run(self):
        while True:
            try:
                self.show_menu()
                menu = self.input_number("메뉴 번호를 선택하세요: ", 1, 5)

                if menu == 1:
                    self.play_quiz()
                elif menu == 2:
                    self.add_quiz()
                elif menu == 3:
                    self.show_quizzes()
                elif menu == 4:
                    self.show_best_score()
                elif menu == 5:
                    self.save_data()
                    print("저장 후 종료합니다.")
                    break

            except KeyboardInterrupt:
                print("\nCtrl+C가 입력되었습니다. 저장 후 안전하게 종료합니다.")
                self.save_data()
                break

            except EOFError:
                print("\n입력 스트림이 종료되었습니다. 저장 후 안전하게 종료합니다.")
                self.save_data()
                break
```

<img width="325" height="195" alt="image" src="https://github.com/user-attachments/assets/4f025af0-8f5d-406a-99da-c6d81413a56c" />

break:반복문이 아직 끝날 차례가 아니더라도, break를 만나는 순간 가장 가까운 반복문 블록을 즉시 탈출하여 그 다음 코드를 실행

---

### `state.json`

퀴즈 데이터와 게임 상태를 저장하는 JSON 파일입니다.

프로그램에서 추가한 퀴즈나 최고 점수 등의 정보가 저장됩니다.


```json
{
    "quizzes": [
        {
            "question": "다음 중 KS D 3867의 소재가 아닌 것은?",
            "choices": [
                "SCM440",
                "SM45C",
                "SNCM220",
                "SNCM420"
            ],
            "answer": 2
        },
        {
            "question": "다음 중 열처리 공정의 종류가 아닌 것은?",
            "choices": [
                "QT",
                "MT",
                "고주파",
                "침탄"
            ],
            "answer": 2
        },
        {
            "question": "다음 중 KS M 5550 No.17875의 색상인 것은?",
            "choices": [
                "검은색",
                "노란색",
                "흰색",
                "녹색"
            ],
            "answer": 3
        },
        {
            "question": "다음 중 인산염 피막의 처리 방벙에 대해 기술 된 규격은?",
            "choices": [
                "KS D 8352",
                "KS D 3607",
                "KS M 5550",
                "KDS 0115-0017"
            ],
            "answer": 1
        },
        {
            "question": "다음 중 KS D 3752 SM45C 소재에서 규정되지 않은 화학원소는?",
            "choices": [
                "C",
                "Si",
                "Mn",
                "Mo"
            ],
            "answer": 4
        },
        {
            "question": "테스트용 퀴즈 추가 입니다.",
            "choices": [
                "선택지 테스트1",
                "선택지 테스트2",
                "선택지 테스트3(정답)",
                "선택지 테스트4"
            ],
            "answer": 3
        }
    ],
    "best_score": 2,
    "best_total": 5
}
```

---

## 6. 실행 방법

### 1단계: 프로젝트 폴더로 이동

```bash
cd E1-2-Mission-1
```

### 2단계: 프로그램 실행

```bash
python main.py
```
---

## 7. 사용 방법

프로그램을 실행하면 콘솔에 메뉴가 출력됩니다.

예시:

```text
===== 퀴즈 게임 =====
1. 퀴즈 풀기
2. 퀴즈 추가
3. 퀴즈 목록 보기
4. 최고 점수 확인
5. 저장 후 종료
```

사용자는 원하는 메뉴 번호를 입력하여 기능을 실행할 수 있습니다.

---

## 8. 프로그램 실행 흐름

전체 실행 흐름은 다음과 같습니다.

```text
사용자
↓
python main.py 실행
↓
main.py에서 QuizGame 객체 생성
↓
quiz_game.py에서 데이터 불러오기
↓
메뉴 출력
↓
사용자 선택에 따라 기능 실행
↓
quiz.py의 Quiz 객체를 이용해 문제 출력 및 정답 확인
↓
결과 저장
```

---

## 9. Git 사용 기록

이 프로젝트에서는 Git을 사용하여 버전 관리를 진행했습니다.

### Git 저장소 초기화

```bash
git init
```

### 변경 파일 추가

```bash
git add .
```

### 커밋 생성

```bash
git commit -m "Init: 프로젝트 기본 파일 생성"
```

### 브랜치 생성 및 이동

```bash
git checkout -b feature/play-quiz
```

### main 브랜치로 이동

```bash
git checkout main
```

### 브랜치 병합

```bash
git merge feature/play-quiz
```

### 원격 저장소 연결

```bash
git remote add origin https://github.com/anahayoung-cpu/E1-2-Mission.git
```

### GitHub에 업로드

```bash
git push
```

### 원격 저장소에서 최신 내용 가져오기

```bash
git pull
```

### 원격 저장소 복제

```bash
git clone https://github.com/anahayoung-cpu/E1-2-Mission.git
```

### 브랜치 구조 확인 : git log --graph

<img width="888" height="1176" alt="image" src="https://github.com/user-attachments/assets/dff3be19-661a-4c2e-8de9-8ecd462ede5f" />


---

## 10. 커밋 이력

프로젝트를 진행하면서 기능 단위로 커밋을 작성했습니다.

### 커밋 규칙

#### 1. 커밋 단위
- 하나의 커밋에는 하나의 논리적 작업만 포함합니다.
- 기능 추가, 버그 수정, 리팩토링, 문서 수정은 가능한 한 분리하여 커밋합니다.
- 여러 파일을 수정하더라도 하나의 목적을 위한 변경이면 하나의 커밋으로 묶을 수 있습니다.

#### 2. 커밋 메시지 형식
커밋 메시지는 다음 형식을 따릅니다.

Prefix: Scope: 설명

예시:
- Feat: Quiz: 퀴즈 시작 기능 추가
- Fix: Save: 점수 저장 파일 생성 오류 수정
- Docs: README: 실행 방법 설명 추가

#### 3. Prefix 종류
- Feat: 새로운 기능 추가
- Fix: 버그 수정
- Docs: 문서 수정
- Refactor: 코드 구조 개선(기능 변화 없음)
- Test: 테스트 코드 추가/수정

#### 4. 커밋 기록
```text
Init: 프로젝트 기본 파일 생성
Chore: 프로젝트 기본 구조 생성
Feat: Quiz 클래스 구현
Feat: QuizGame 클래스와 기본 기능 구현
Chore: 오타수정
Chore: json 저장
Feat: 퀴즈 시작 안내 문구 추가
Feat: 퀴즈 시작 안내 문구 수정
Docs: README 작성
Feat: 퀴즈 문제 변경
Docs: README 업데이트
```

---

## 11. 브랜치 전략

기본 브랜치는 `main`을 사용했습니다.

새로운 기능은 별도의 기능 브랜치에서 작업한 뒤, 작업이 완료되면 `main` 브랜치에 병합했습니다.

예시:

```bash
git checkout -b feature/play-quiz
```

기능 구현 후:

```bash
git checkout main
git merge feature/play-quiz
```


---

## 12. 대규모(1000개 이상) 퀴즈에 대한 성능·메모리·검색속도 테스트

```bash
import json
import time
import tracemalloc

TEST_FILE = "test_quizzes.json"


def make_dummy_quizzes(n=1000):
    quizzes = []
    for i in range(n):
        quizzes.append({
            "id": i,
            "question": f"문제 {i}",
            "answer": f"정답 {i}",
            "category": "테스트",
            "difficulty": "easy"
        })
    return quizzes


def create_test_file(n=1000):
    quizzes = make_dummy_quizzes(n)
    with open(TEST_FILE, "w", encoding="utf-8") as f:
        json.dump(quizzes, f, ensure_ascii=False, indent=2)


def load_quizzes():
    with open(TEST_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def find_quiz_linear(quizzes, target_id):
    for quiz in quizzes:
        if quiz["id"] == target_id:
            return quiz
    return None


def save_quizzes(quizzes):
    with open(TEST_FILE, "w", encoding="utf-8") as f:
        json.dump(quizzes, f, ensure_ascii=False, indent=2)


def benchmark():
    print("=== 테스트 파일 생성 ===")
    create_test_file(1000)

    print("=== 메모리/로드 테스트 ===")
    tracemalloc.start()

    start = time.perf_counter()
    quizzes = load_quizzes()
    load_time = time.perf_counter() - start

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"로드 시간: {load_time:.6f}초")
    print(f"현재 메모리: {current / 1024:.2f} KB")
    print(f"최대 메모리: {peak / 1024:.2f} KB")

    print("\n=== 검색 테스트 ===")
    start = time.perf_counter()
    for _ in range(1000):  # 여러 번 반복해서 측정
        find_quiz_linear(quizzes, 999)  # 마지막 항목 탐색 = 최악에 가까운 경우
    search_time = time.perf_counter() - start

    print(f"1000회 검색 시간: {search_time:.6f}초")
    print(f"1회 평균 검색 시간: {search_time / 1000:.10f}초")

    print("\n=== 저장 테스트 ===")
    quizzes[0]["question"] = "수정된 문제"

    start = time.perf_counter()
    save_quizzes(quizzes)
    save_time = time.perf_counter() - start

    print(f"저장 시간: {save_time:.6f}초")


if __name__ == "__main__":
    benchmark()
```
## 1000개 퀴즈 성능 테스트

### 테스트 조건
- 데이터 수: 1000개 더미 퀴즈
- 저장 형식: JSON
- 측정 항목: 로드 시간, 검색 시간, 저장 시간, 메모리 사용량
- 측정 방법: `time.perf_counter()`, `tracemalloc` 사용

### 테스트 방식
- 프로그램 시작 시 전체 JSON 파일을 로드
- ID가 999인 퀴즈를 1000회 반복 검색
- 퀴즈 1개 수정 후 전체 JSON 파일 다시 저장

### 결과

<img width="531" height="339" alt="image" src="https://github.com/user-attachments/assets/8937f8be-c8f3-4de4-8c20-b64a36b99b66" />


### 분석
- 현재 구조는 전체 데이터를 메모리에 올리므로 데이터 수 증가에 따라 메모리 사용량이 증가한다.
- 검색은 리스트 순차 탐색 방식이므로 O(n)이다.
- 저장은 전체 JSON 파일을 다시 쓰므로 데이터가 많아질수록 저장 비용이 증가한다.

### 개선 방향
- ID 기반 딕셔너리 인덱스 도입
- 화면 출력 페이징 적용
- 데이터가 더 커질 경우 SQLite 등으로 저장 방식 변경 고려

---

## 13. 백업 파일 생성

### 백업 및 복구 정책

이 프로젝트는 `state.json` 저장 전 기존 파일을 `state.json.bak`로 백업합니다.

#### 저장 정책
- `state.json`이 이미 존재하면, 새로 저장하기 전에 `state.json.bak` 파일을 생성합니다.
- 이를 통해 최근 정상 저장본 1개를 보관합니다.

#### 복구 절차
1. 프로그램 시작 시 `state.json`을 읽습니다.
2. 파일이 없거나 JSON 손상이 있으면 `state.json.bak`로 복구를 시도합니다.
3. 백업 복구가 성공하면 다시 `state.json`에 저장합니다.
4. 백업도 실패하면 기본 데이터로 초기화하고 저장합니다.

#### 한계
- 현재는 최근 1개 백업만 유지합니다.
- 필요하면 추후 다중 백업(날짜/시간 기반)으로 확장할 수 있습니다.

기능 구현

```bash
import os
import json
import shutil

STATE_FILE = "state.json"
BACKUP_FILE = "state.json.bak"

def save_data(self):
    data = {
        "quizzes": [quiz.to_dict() for quiz in self.quizzes]
    }

    try:
        # 기존 state.json이 있으면 백업 생성
        if os.path.exists(STATE_FILE):
            shutil.copyfile(STATE_FILE, BACKUP_FILE)

        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    except OSError as e:
        print(f"데이터 저장 중 오류가 발생했습니다: {e}")

def load_data(self):
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.quizzes = [Quiz.from_dict(q) for q in data.get("quizzes", [])]

    except (FileNotFoundError, json.JSONDecodeError, OSError):
        print("state.json 파일에 문제가 있습니다. 백업 파일로 복구를 시도합니다.")

        try:
            with open(BACKUP_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            self.quizzes = [Quiz.from_dict(q) for q in data.get("quizzes", [])]
            print("백업 파일에서 데이터를 복구했습니다.")

            # 복구한 내용을 다시 원본 파일에 저장
            self.save_data()

        except (FileNotFoundError, json.JSONDecodeError, OSError):
            print("백업 파일도 사용할 수 없어 기본 데이터로 초기화합니다.")
            self.quizzes = self.create_default_quizzes()
            self.save_data()

```
현재 프로젝트는 `state.json` 저장 전 기존 파일을 `state.json.bak`로 백업합니다.
로드 시 `state.json`이 손상되었으면 `.bak` 파일로 복구를 시도하고,
백업도 실패하면 기본 데이터로 초기화합니다.

---

## 14. 요구사항 변경 시 예상 수정 범위
이 프로젝트는 퀴즈 모델, 점수 계산, 파일 저장/복구 기능이 서로 연결되어 있습니다.
따라서 요구사항이 변경되면 아래 항목을 함께 확인해야 합니다.

### 1. 점수 계산 규칙 변경
예: 정답 점수 변경, 오답 감점 추가, 난이도별 점수 차등 적용

수정 대상:
- 점수 계산 로직이 있는 메서드(예: `play_quiz()`)
- 점수 관련 속성(예: `self.score`)
- 점수 출력 문구
- 점수를 저장하는 경우 `save_data()` / `load_data()`

### 2. 퀴즈 데이터 구조 변경
예: `hint`, `difficulty`, `category` 속성 추가

수정 대상:
- `Quiz` 클래스
- `__init__`
- `to_dict()`
- `from_dict()`
- 기본 퀴즈 생성 부분
- `save_data()` / `load_data()`

### 3. 저장 형식 변경
예: `state.json`에 사용자 기록, 통계, 마지막 실행 정보 추가

수정 대상:
- `save_data()`
- `load_data()`
- 기본값 초기화 로직
- 백업/복구 로직(`state.json.bak`)

### 4. 입력 방식 변경
예: 메뉴 선택 방식 변경, 숫자 입력 검증 강화

수정 대상:
- 입력 처리 메서드(예: `input_number()`)
- 메뉴 처리 로직
- 예외 처리(`ValueError`, `KeyboardInterrupt`, `EOFError`)

### 5. 복구 정책 변경
예: 기본 초기화 대신 백업 우선 복구, 다중 백업 추가

수정 대상:
- `save_data()`
- `load_data()`
- 백업 파일 관리 방식
- README 문서의 복구 절차 설명

## 유지보수 시 확인 사항
요구사항이 바뀌면 한 부분만 수정하지 않고,  
`Quiz 모델 → 점수 계산 → 저장/복구 → 입력 처리 → 문서` 순서로 함께 점검해야 합니다.


---

## 15. 프로젝트 요약

이 프로젝트는 Python을 이용해 콘솔 기반 퀴즈 게임을 구현한 과제입니다.

`main.py`, `quiz.py`, `quiz_game.py`로 파일을 나누어 각각 실행, 퀴즈 문제, 게임 진행 역할을 담당하게 했습니다.

또한 JSON 파일을 사용하여 퀴즈 데이터와 점수를 저장하고, Git과 GitHub를 사용하여 프로젝트를 관리했습니다.
