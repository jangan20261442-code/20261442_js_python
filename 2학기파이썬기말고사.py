# Python 3.10 이상 / VS Code에서 실행 / tkinter는 파이썬에 기본 포함 (pip 설치 불필요)
import tkinter as tk ##tkinter 모듈을 tk라는 이름으로 불러오기
from tkinter import messagebox ##경고, 안내창을 만들려고 message box 서브 모듈을 불러오기

MAX_TASKS = 10 ##할 일 최대 개수 10개를 한 곳에서 수정, 관리하려고 상수 선언
MAX_LENGTH = 20 ## 최대 글자 수를 20자로 한 곳에서 수정, 관리하력 상수 선언
tasks = [] ##할 일 등을 담아둘 빈 리스트
done = [] ##각 할 일 완료 여부를 task와 같은 순서로 맞추기 위한 빈 리스트

def clean_text(text): ##입력 문자열 앞 뒤 공백 정리 함수
    return text.strip() ##중복 등록 방지

def add_task(): ## 입력 검증 후 할 일 목록 추가 함수 정의
    text = clean_text(entry.get()) ##입력 검증 후 할 일을 가져와 앞 뒤 공백 제거 후 저장
    if text == "": ##공백 제거 후 빈 문자열인지 검수
        messagebox.showwarning("경고", "할 일을 입력하세요.") ##암것도 안적으면 경고창 띄우기
        return ##추가 로직 실행 X 조기 종료
    if len(text) > MAX_LENGTH: ##글자 수 20자 넘기는지 검사
        messagebox.showinfo("알림", f"할 일은 {MAX_LENGTH}자 이내로 입력하세요.") ##글자 수 초과 시 안내창 띄우기
        return ##추가 로직 실행 X 조기 종료
    if len(tasks) >= MAX_TASKS: ##등록된 할 일 개수가 10개 이상인지 검사
        messagebox.showinfo("알림", f"할 일은 최대 {MAX_TASKS}개까지 가능합니다.") ##최대 개수에 도달했다는 안내창 띄우기
        return ##추가 로직 실행 X 조기 종료
    if text in tasks: ##이미 같은게 할 일 목록에 있는지 중복 확인
        messagebox.showinfo("알림", "이미 같은 할 일이 있습니다.") ##중복된거라고 안내창 띄우기
        return ##추가 로직 실행 X 조기 종료
    tasks.append(text) ##모든 검사를 통과한 할 일을 tasks 리스트 끝에 추가
    done.append(False) ##새 할 일을 미완료 상태로 done 리스트에 추가
    entry.delete(0, tk.END) ##입력창 내용을 지워 다음에 쓰기 편하게
    refresh_list() ##새항목이 반영된 리스트를 제시

def toggle_done(): ##선택 항목의 완료, 미완료 상태를 바꾸는 함수
    selected = listbox.curselection() ##Listbox에서 현재 선택한 항목의 위치 정보 제공
    if not selected: ##아무 것도 안고른건지 아닌지 확인
        messagebox.showwarning("경고", "완료할 항목을 선택하세요.") ##완료할 항목 먼저 고르게 안내창 띄우기
        return ##추가 로직 실행 X 조기 종료
    index = selected[0] ##선택 항목 중 첫 인덱스를 꺼내 위치 특정
    done[index] = not done[index] ##해당화목의 True는 False로 False는 True로 반전
    refresh_list() ##화면에 수정 사항을 갱신

def delete_task(): ##선택한 할 일 하나를 삭제하는 함수 정의
    selected = listbox.curselection() ##Listbox에서 현재 선택한 항목의 위치 정보 제공
    if not selected: ##삭제할거 골랐는지 확인
        messagebox.showwarning("경고", "삭제할 항목을 선택하세요.") ##선택하라고 경고창 띄우기
        return ##추가 로직 실행 X 조기 종료
    index = selected[0] ##삭제할 인덱스 추출
    del tasks[index] ##선택한 할 일 리스트에서 삭제
    del done[index] ##done 리스트에서 완료된 걸 같이 지워 두 리스트의 순서 맞추기
    refresh_list() ##삭제 항목이 없어진 새걸로 갱신

def clear_done(): ##완료된 항목들을 한번에 삭제시키는 함수 정의
    i = len(tasks) - 1 ##앞부터 지우면 뒤에 있는게 당겨져서 넘어갈 수 있어서 끝부터 시작
    while i >= 0: ##0번부터 거꾸로 확인하게 반복 조건 지정
        if done[i]: ##현재 항목이 True인지 검사
            del tasks[i] ##완료된 걸 tasks 리스트에서 삭제
            del done[i] ##done 리스트에서도 함께 삭제
        i -= 1 ##다음 항목을 검사하려고 인덱스 i를 1씩 줄이기
    refresh_list() ##다시 갱신

def count_done(): ##완료된 항목 개수를 세는 함수 정의
    return done.count(True) ##done 리스트에서 True 개수 세기

def count_pending(): ##미완료 항목 개수 세는 함수 정의
    return len(tasks) - count_done() ##전체 - 완료 개수= 미완료 개수

def refresh_list(): ##현재 데이터 기준으로 갱신하는 함수 정의
    listbox.delete(0, tk.END) ##갱신시 중복 안생기게 리스트 박스 먼저 비우기
    done_count = count_done() ##완료 개수를 미리 구해 변수에 저장
    for i, task in enumerate(tasks): ##i와 할 일을 함께 꺼내서 목록 순회
        mark = "[v]" if done[i] else "[]" ##완료 여부를 체크된 박스 그냥 빈 박스 두개 중 하나 선택
        listbox.insert(tk.END, f"{mark} {task}") ##기호랑 할일을 합쳐 리스트 박스 끝에 추가
    rate = done_count / len(tasks) * 100 if tasks else 0 ##목록이 비었을 때 0으로 완료 비율을 %로 계산
    status.config(text=f"전체 {len(tasks)}개 / 완료 {done_count}개 / 미완료 {count_pending()}개 / 달성률 {rate:.0f}%") ##전체, 완료, 미완료 개수와 소수점 없는 달성률 상태 레벨 텍스트로 표시

root = tk.Tk() ##기본창 root 객체 생성
root.title("할 일 관리 프로그램") ##제목줄에 이름 설정
root.geometry("380x440") ##메인창 크기 설정 380x440 픽셀

title_label = tk.Label(root, text="할 일 목록", font=("맑은 고딕", 14, "bold")) ##제목 라벨 글꼴 맑은 고딕, 크기 설정
title_label.pack(pady=8) ##제목이 위쪽부터 여백 8이되게 배치

entry = tk.Entry(root, width=30, font=("맑은 고딕", 11)) ##사용자가 할 일 입력하는 입력창 생성
entry.pack(pady=4) ##위에서 여백 4에 배치
entry.bind("<Return>", lambda event: add_task()) ##Enter키를 눌러도 이벤트 발생하도록 연결

button_frame = tk.Frame(root) ##여러 버튼을 격자 형태로 묶어 배치하도록 컨테이너 생성
button_frame.pack(pady=4) ##메인에서 세로 여백 4를 두고 배치
tk.Button(button_frame, text="추가", width=8, command=add_task).grid(row=0, column=0, padx=3) ##추가라는 add_task에 연결된 버튼을 0항 0열에 배치
tk.Button(button_frame, text="완료 표시", width=8, command=toggle_done).grid(row=0, column=1, padx=3) ##완료 표시라는 toggle_done에 연결된 버튼을 0항 1열에 배치
tk.Button(button_frame, text="삭제", width=8, command=delete_task).grid(row=0, column=2, padx=3) ##삭제라는 delete_task에 연결된 버튼을 0항 2열에 배치
tk.Button(button_frame, text="완료 항목 지우기", width=18, command=clear_done).grid(row=1, column=0, columnspan=3, pady=4) ##완료 항목 지우기라는 clear_done에 연결된 버튼을 1행 3열에 배치한다

listbox = tk.Listbox(root, width=40, height=12, font=("맑은 고딕", 11)) ##할 일 목록을 보여줄 Listbox 위젯을 크기 설정해 생성
listbox.pack(pady=6) ##세로 여백 6을 두고 배치

status = tk.Label(root, text="", font=("맑은 고딕", 10)) ##하단에 전체, 완료, 미완료, 달성률 요약 문구를 보여줄 라벨 생성
status.pack(pady=4) ##세로 여백 4를 두고 배치

refresh_list() ##프로그램 시작 직후 초기 목록과 0%가 보이게 갱신
root.mainloop() ##창이 닫히기 전까지 마우스, 키보드 이벤트가 되고 화면이 유지되도록 메인루프 실행