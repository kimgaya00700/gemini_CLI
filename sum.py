def main():
    try:
        # 두 개의 숫자를 입력받습니다.
        num1 = float(input("첫 번째 숫자를 입력하세요: "))
        num2 = float(input("두 번째 숫자를 입력하세요: "))
        
        # 합계를 계산합니다.
        result = num1 + num2
        
        # 결과를 출력합니다.
        print(f"{num1} + {num2} = {result}")
    except ValueError:
        print("오류: 숫자만 입력 가능합니다.")

if __name__ == "__main__":
    main()
