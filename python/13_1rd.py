
## 변수 선언 부분 ##
inFp, outFp = None, None  # 입력 파일(원본)과 출력 파일(결과)을 연결할 파일 객체 변수 초기화
inStr, outStr = "", ""    # 파일에서 읽어 온 한 줄과 변환된 한 줄을 저장할 문자열 변수
i = 0                     # 한 줄 내의 각 문자 위치를 가리킬 인덱스 변수
secu = 0                  # 암호화(+100) 또는 암호 해석(-100)에 사용할 이동 값

## 메인 코드 부분 ##
secuYN = input(" 1. 암호화 2. 암호 해석 중 선택 : ")  # 사용자에게 작업 종류 입력받기
inFname = input("입력 파일명을 입력하세요 : ")          # 읽어 들일 원본 파일의 경로와 이름 입력받기
outFname = input("출력 파일명을 입력하세요 : ")        # 변환 결과를 저장할 새 파일의 경로와 이름 입력받기

if secuYN == "1":     # '1'(암호화)을 선택한 경우
    secu = 100       # 각 문자의 유니코드 값에 100을 더하도록 설정
elif secuYN == "2":  # '2'(암호 해석)를 선택한 경우
    secu = -100      # 각 문자의 유니코드 값에서 100을 빼도록 설정

inFp = open("C:\\Users\\Admin\\Documents\\20261446_js_python\\python\\" + inFname, 'r', encoding='utf-8')   # 원본 파일을 읽기 모드로 열기
outFp = open("C:\\Users\\Admin\\Documents\\20261446_js_python\\python\\" + outFname, 'w', encoding='utf-8') # 결과 파일을 쓰기 모드로 열기
 
  

while True:                  # 파일 끝에 도달할 때까지 한 줄씩 반복 처리
    inStr = inFp.readline()  # 입력 파일에서 한 줄을 읽어 저장

    if not inStr:    # 더 이상 읽을 내용이 없는지 확인
        break        # while 반복문 종료

    outStr = ""      # 변환할 문자열 초기화

    for i in range(0, len(inStr)):  # 글자 수만큼 반복
        ch = inStr[i]               # i번째 글자 추출
        chNum = ord(ch)              # 글자를 유니코드 숫자로 변환
        chNum = chNum + secu         # 암호화 또는 해석 수치 적용
        ch2 = chr(chNum)             # 숫자를 다시 문자로 변환
        outStr = outStr + ch2       # 변환된 문자를 문자열에 이어 붙임

    outFp.write(outStr)      # 변환된 문자열을 출력 파일에 기록

outFp.close()                # 출력 파일 닫기
inFp.close()                 # 입력 파일 닫기

print('%s --> %s 변환 완료' % (inFname, outFname))  # 변환 완료 안내 메시지 출력
