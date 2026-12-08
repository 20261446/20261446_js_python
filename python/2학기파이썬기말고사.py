
import tkinter as tk                                                                    # 2 tkinter GUI 기능을 사용하기 위해 불러옵니다.
from tkinter import messagebox                                                          # 3 경고창과 안내창을 사용하기 위해 불러옵니다.


MAX_TASKS = 10                                                                          # 5 할 일을 최대 10개까지 추가하도록 제한합니다.
MAX_LENGTH = 20                                                                         # 6 할 일의 글자 수를 20자로 제한합니다.
tasks = []                                                                              # 7 할 일 내용을 저장할 빈 리스트를 만듭니다.
done = []                                                                               # 8 각 할 일의 완료 여부를 저장할 빈 리스트를 만듭니다.


def clean_text(text):                                                                   # 10 입력 내용을 정리하는 함수를 만듭니다.
    return text.strip()                                                                 # 11 입력 내용의 앞뒤 공백을 제거합니다.


def add_task():                                                                         # 13 할 일을 추가하는 함수를 만듭니다.
    text = clean_text(entry.get())                                                      # 14 입력창의 내용을 가져와 공백을 정리합니다.
    if text == "":                                                                      # 15 입력 내용이 비어 있는지 확인합니다.
        messagebox.showwarning("경고", "할 일을 입력하세요.")                              # 16 입력이 비어 있으면 경고창을 띄웁니다.
        return                                                                          # 17 조건에 해당하면 함수 실행을 종료합니다.
    if len(text) > MAX_LENGTH:                                                          # 18 입력한 글자 수가 제한을 넘는지 확인합니다.
        messagebox.showinfo("알림", f"할 일은 {MAX_LENGTH}자 이내로 입력하세요.")           # 19 글자 수 초과 안내창을 띄웁니다.
        return                                                                          # 20 조건에 해당하면 함수 실행을 종료합니다.
    if len(tasks) >= MAX_TASKS:                                                         # 21 이미 최대 개수에 도달했는지 확인합니다.
        messagebox.showinfo("알림", f"할 일은 최대 {MAX_TASKS}개까지 가능합니다.")          # 22 개수 초과 안내창을 띄웁니다.
        return                                                                          # 23 조건에 해당하면 함수 실행을 종료합니다.
    if text in tasks:                                                                   # 24 같은 내용이 이미 목록에 있는지 확인합니다.
        messagebox.showinfo("알림", "이미 같은 할 일이 있습니다.")                          # 25 중복 입력 안내창을 띄웁니다.
        return                                                                          # 26 중복이면 함수 실행을 종료합니다.
    tasks.append(text)                                                                  # 27 입력한 할 일을 목록에 추가합니다.
    done.append(False)                                                                  # 28 새 할 일을 미완료 상태로 저장합니다.
    entry.delete(0, tk.END)                                                             # 29 입력창의 내용을 비웁니다.
    refresh_list()                                                                      # 30 변경된 내용으로 목록을 갱신합니다.


def toggle_done():                                                                      # 32 선택한 할 일의 완료 상태를 변경하는 함수를 만듭니다.
    selected = listbox.curselection()                                                   # 33 목록에서 선택한 항목을 확인합니다.
    if not selected:                                                                    # 34 항목이 선택되었는지 확인합니다.
        messagebox.showwarning("경고", "완료할 항목을 선택하세요.")                        # 35 선택 안내창을 띄웁니다.
        return                                                                          # 36 선택하지 않았다면 함수 실행을 종료합니다.
    index = selected[0]                                                                 # 37 선택한 항목의 위치를 저장합니다.
    done[index] = not done[index]                                                       # 38 해당 항목의 완료 상태를 반대로 변경합니다.
    refresh_list()                                                                      # 39 변경된 완료 상태를 목록에 반영합니다.


def delete_task():                                                                      # 41 선택한 할 일을 삭제하는 함수를 만듭니다.
    selected = listbox.curselection()                                                   # 42 목록에서 선택한 항목을 확인합니다.
    if not selected:                                                                    # 43 삭제할 항목이 선택되었는지 확인합니다.
        messagebox.showwarning("경고", "삭제할 항목을 선택하세요.")                        # 44 선택 안내창을 띄웁니다.
        return                                                                          # 45 선택하지 않았다면 함수 실행을 종료합니다.
    index = selected[0]                                                                 # 46 선택한 항목의 위치를 저장합니다.
    del tasks[index]                                                                    # 47 선택한 할 일 내용을 삭제합니다.
    del done[index]                                                                     # 48 삭제한 할 일의 완료 상태도 함께 삭제합니다.
    refresh_list()                                                                      # 49 삭제된 내용을 반영해 목록을 갱신합니다.


def clear_done():                                                                       # 51 완료된 항목을 모두 삭제하는 함수를 만듭니다.
    i = len(tasks) - 1                                                                  # 52 마지막 항목의 위치를 저장합니다.
    while i >= 0:                                                                       # 53 첫 번째 항목까지 거꾸로 반복합니다.
        if done[i]:                                                                     # 54 현재 항목이 완료 상태인지 확인합니다.
            del tasks[i]                                                                # 55 완료된 할 일 내용을 삭제합니다.
            del done[i]                                                                 # 56 해당 항목의 완료 상태도 삭제합니다.
        i -= 1                                                                          # 57 다음으로 앞에 있는 항목을 확인하도록 위치를 줄입니다.
    refresh_list()                                                                      # 58 삭제 결과를 목록에 반영합니다.


def count_done():                                                                       # 60 완료된 항목의 개수를 계산하는 함수를 만듭니다.
    return done.count(True)                                                             # 61 완료 상태가 True인 항목의 개수를 반환합니다.


def count_pending():                                                                    # 63 미완료 항목의 개수를 계산하는 함수를 만듭니다.
    return len(tasks) - count_done()                                                    # 64 전체 개수에서 완료 개수를 빼 미완료 개수를 반환합니다.


def refresh_list():                                                                     # 66 목록 화면을 갱신하는 함수를 만듭니다.
    listbox.delete(0, tk.END)                                                           # 67 목록창에 표시된 기존 항목을 모두 지웁니다.
    done_count = count_done()                                                           # 68 완료된 항목의 개수를 계산합니다.
    for i, task in enumerate(tasks):                                                    # 69 모든 할 일을 위치와 함께 하나씩 확인합니다.
        mark = "[v]" if done[i] else "[ ]"                                              # 70 완료 여부에 따라 표시 문자를 정합니다.
        listbox.insert(tk.END, f"{mark} {task}")                                        # 71 표시 문자와 할 일 내용을 목록창에 추가합니다.
    rate = done_count / len(tasks) * 100 if tasks else 0                                # 72 전체 항목이 있을 때 달성률을 계산하고, 없으면 0으로 정합니다.
    status.config(text=f"전체 {len(tasks)}개 / 완료 {done_count}개 / 미완료 {count_pending()}개 / 달성률 {rate:.0f}%")  # 73 전체·완료·미완료 개수와 달성률을 표시합니다.


root = tk.Tk()                                                                          # 75 프로그램의 기본 창을 만듭니다.
root.title("할 일 관리 프로그램")                                                         # 76 창의 제목을 설정합니다.
root.geometry("380x440")                                                                # 77 창의 너비와 높이를 설정합니다.


title_label = tk.Label(root, text="할 일 목록", font=("맑은 고딕", 14, "bold"))           # 79 화면 위쪽에 제목을 표시할 라벨을 만듭니다.
title_label.pack(pady=8)                                                                # 80 제목 라벨의 위치와 위아래 여백을 설정합니다.


entry = tk.Entry(root, width=30, font=("맑은 고딕", 11))                                 # 82 할 일을 입력할 입력창을 만듭니다.
entry.pack(pady=4)                                                                      # 83 입력창의 위치와 위아래 여백을 설정합니다.
entry.bind("<Return>", lambda event: add_task())                                        # 84 Enter 키를 누르면 할 일을 추가하도록 설정합니다.


button_frame = tk.Frame(root)                                                           # 86 버튼들을 배치할 공간을 만듭니다.
button_frame.pack(pady=4)                                                               # 87 버튼 공간의 위치와 위아래 여백을 설정합니다.
tk.Button(button_frame, text="추가", width=8, command=add_task).grid(row=0, column=0, padx=3)  # 88 추가 버튼을 만들고 누르면 할 일 추가 함수를 실행합니다.
tk.Button(button_frame, text="완료 표시", width=8, command=toggle_done).grid(row=0, column=1, padx=3)  # 89 완료 표시 버튼을 만들고 누르면 완료 상태 변경 함수를 실행합니다.
tk.Button(button_frame, text="삭제", width=8, command=delete_task).grid(row=0, column=2, padx=3)  # 90 삭제 버튼을 만들고 누르면 선택한 항목을 삭제합니다.
tk.Button(button_frame, text="완료 항목 지우기", width=18, command=clear_done).grid(row=1, column=0, columnspan=3, pady=4)  # 91 완료 항목 삭제 버튼을 만들고 누르면 완료된 항목을 모두 지웁니다.


listbox = tk.Listbox(root, width=40, height=12, font=("맑은 고딕", 11))                  # 93 할 일 목록을 보여줄 목록창을 만듭니다.
listbox.pack(pady=6)                                                                    # 94 목록창의 위치와 위아래 여백을 설정합니다.


status = tk.Label(root, text="", font=("맑은 고딕", 10))                                 # 96 전체·완료·미완료 개수와 달성률을 표시할 라벨을 만듭니다.
status.pack(pady=4)                                                                     # 97 상태 표시 라벨의 위치와 위아래 여백을 설정합니다.


refresh_list()                                                                          # 99 프로그램을 시작할 때 목록과 상태 정보를 처음으로 표시합니다.
root.mainloop()                                                                         # 100 창이 닫힐 때까지 프로그램의 GUI 이벤트를 실행합니다.
