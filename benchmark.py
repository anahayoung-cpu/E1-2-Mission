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