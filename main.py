"""
PDF 병합 프로그램
사용자가 여러 PDF 파일을 선택하여 하나의 PDF로 병합하는 데스크탑 애플리케이션
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
from typing import List
import pypdf


def select_files(file_list: tk.Listbox) -> None:
    """PDF 파일 선택 다이얼로그 표시 및 리스트에 추가"""
    files = filedialog.askopenfilenames(
        title="PDF 파일 선택",
        filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
    )
    
    for file in files:
        file_list.insert(tk.END, file)


def remove_selected(file_list: tk.Listbox) -> None:
    """선택된 파일을 리스트에서 제거"""
    selection = file_list.curselection()
    for index in reversed(selection):
        file_list.delete(index)


def move_up(file_list: tk.Listbox) -> None:
    """선택된 파일을 위로 이동"""
    selection = file_list.curselection()
    if not selection or selection[0] == 0:
        return
    
    for index in selection:
        item = file_list.get(index)
        file_list.delete(index)
        file_list.insert(index - 1, item)
        file_list.selection_set(index - 1)


def move_down(file_list: tk.Listbox) -> None:
    """선택된 파일을 아래로 이동"""
    selection = file_list.curselection()
    if not selection or selection[-1] == file_list.size() - 1:
        return
    
    for index in reversed(selection):
        item = file_list.get(index)
        file_list.delete(index)
        file_list.insert(index + 1, item)
        file_list.selection_set(index + 1)


def merge_pdfs(file_paths: List[str], output_path: str) -> bool:
    """PDF 파일들을 병합하여 저장"""
    try:
        writer = pypdf.PdfWriter()
        
        for file_path in file_paths:
            reader = pypdf.PdfReader(file_path)
            for page in reader.pages:
                writer.add_page(page)
        
        with open(output_path, 'wb') as output_file:
            writer.write(output_file)
        
        return True
    
    except Exception as e:
        messagebox.showerror("오류", f"PDF 병합 중 오류가 발생했습니다:\n{str(e)}")
        return False


def start_merge(file_list: tk.Listbox) -> None:
    """병합 프로세스 시작"""
    # 파일 개수 확인
    if file_list.size() < 2:
        messagebox.showwarning("경고", "최소 2개 이상의 PDF 파일을 선택해주세요.")
        return
    
    # 파일 리스트 가져오기
    file_paths = list(file_list.get(0, tk.END))
    
    # 저장 위치 선택
    output_file = filedialog.asksaveasfilename(
        title="병합된 PDF 저장",
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")],
        initialfile="merged.pdf"
    )
    
    if not output_file:
        return
    
    # PDF 병합 실행
    if merge_pdfs(file_paths, output_file):
        messagebox.showinfo("완료", f"PDF 병합이 완료되었습니다.\n\n저장 위치:\n{output_file}")


def create_gui() -> None:
    """메인 GUI 생성"""
    # 메인 윈도우
    root = tk.Tk()
    root.title("PDF 병합 프로그램")
    root.geometry("700x500")
    root.resizable(True, True)
    
    # 스타일 설정
    style = ttk.Style()
    style.theme_use('clam')
    
    # 메인 프레임
    main_frame = ttk.Frame(root, padding="10")
    main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    # 제목
    title_label = ttk.Label(
        main_frame, 
        text="PDF 병합 프로그램",
        font=("Helvetica", 16, "bold")
    )
    title_label.grid(row=0, column=0, columnspan=3, pady=10)
    
    # 파일 리스트 프레임
    list_frame = ttk.LabelFrame(main_frame, text="선택된 PDF 파일 목록", padding="5")
    list_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
    
    # 스크롤바가 있는 리스트박스
    scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL)
    file_list = tk.Listbox(
        list_frame,
        selectmode=tk.EXTENDED,
        yscrollcommand=scrollbar.set,
        height=15,
        font=("Courier", 9)
    )
    scrollbar.config(command=file_list.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    file_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    
    # 버튼 프레임
    button_frame = ttk.Frame(main_frame)
    button_frame.grid(row=2, column=0, columnspan=3, pady=10)
    
    # 파일 선택 버튼
    select_btn = ttk.Button(
        button_frame,
        text="📁 PDF 선택하기",
        command=lambda: select_files(file_list),
        width=20
    )
    select_btn.grid(row=0, column=0, padx=5)
    
    # 선택 제거 버튼
    remove_btn = ttk.Button(
        button_frame,
        text="❌ 선택 제거",
        command=lambda: remove_selected(file_list),
        width=15
    )
    remove_btn.grid(row=0, column=1, padx=5)
    
    # 순서 조정 프레임
    order_frame = ttk.Frame(main_frame)
    order_frame.grid(row=3, column=0, columnspan=3, pady=5)
    
    ttk.Label(order_frame, text="순서 조정:").grid(row=0, column=0, padx=5)
    
    up_btn = ttk.Button(
        order_frame,
        text="⬆ 위로",
        command=lambda: move_up(file_list),
        width=10
    )
    up_btn.grid(row=0, column=1, padx=5)
    
    down_btn = ttk.Button(
        order_frame,
        text="⬇ 아래로",
        command=lambda: move_down(file_list),
        width=10
    )
    down_btn.grid(row=0, column=2, padx=5)
    
    # 병합 버튼
    merge_btn = ttk.Button(
        main_frame,
        text="🔗 PDF 병합하기",
        command=lambda: start_merge(file_list),
        width=30
    )
    merge_btn.grid(row=4, column=0, columnspan=3, pady=15)
    
    # 사용 안내
    info_label = ttk.Label(
        main_frame,
        text="💡 사용법: PDF 파일 선택 → 순서 조정 → 병합하기",
        font=("Helvetica", 9),
        foreground="gray"
    )
    info_label.grid(row=5, column=0, columnspan=3)
    
    # 그리드 가중치 설정
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)
    main_frame.columnconfigure(0, weight=1)
    main_frame.rowconfigure(1, weight=1)
    
    # 프로그램 실행
    root.mainloop()


def main() -> None:
    """프로그램 진입점"""
    create_gui()


if __name__ == "__main__":
    main()

