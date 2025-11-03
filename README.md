# PDF 병합 프로그램

여러 개의 PDF 파일을 선택하여 하나의 PDF로 병합하는 윈도우 데스크탑 애플리케이션입니다.

## 개요

Python과 tkinter를 기반으로 구현된 간단하고 직관적인 PDF 병합 도구입니다. 복잡한 설정 없이 클릭 몇 번으로 PDF 파일을 병합할 수 있습니다.

## 주요 기능

- ✅ 다중 PDF 파일 선택
- ✅ 파일 순서 조정 (위로/아래로 이동)
- ✅ 선택된 파일 제거
- ✅ 병합된 파일 저장 위치 지정
- ✅ 간단하고 직관적인 GUI

## 환경 요구사항

- **Python:** 3.11.12 이상
- **운영체제:** Windows 10 이상, macOS, Linux
- **필수 라이브러리:** pypdf, tkinter (기본 포함)

## 설치 방법

### 1. Python 실행 방식

```bash
# 저장소 클론 또는 다운로드
cd mergedPDF

# 가상환경 생성 (권장)
python -m venv venv

# 가상환경 활성화
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 패키지 설치
pip install -r requirements.txt
```

### 2. EXE 파일 생성 (Windows)

```bash
# PyInstaller로 실행 파일 생성
pyinstaller --onefile --windowed --name="PDF병합" main.py

# 생성된 파일 위치: dist/PDF병합.exe
```

## 실행 방법

### Python으로 실행

```bash
python main.py
```

### EXE 파일 실행 (Windows)

`dist/PDF병합.exe` 파일을 더블클릭하여 실행

## 사용법

1. **PDF 선택하기** 버튼을 클릭하여 병합할 PDF 파일들을 선택합니다.
2. 선택된 파일 목록에서 순서를 조정합니다 (⬆ 위로 / ⬇ 아래로).
3. 불필요한 파일은 선택 후 **선택 제거** 버튼으로 제거합니다.
4. **PDF 병합하기** 버튼을 클릭합니다.
5. 저장 위치와 파일명을 지정하고 저장합니다.
6. 병합 완료 메시지를 확인합니다.

## 프로젝트 구조

```
mergedPDF/
├── main.py              # 메인 프로그램 (GUI + 병합 기능)
├── requirements.txt     # 필수 패키지 목록
└── README.md           # 프로젝트 설명서
```

## 기술 스택

- **언어:** Python 3.11.12
- **GUI:** tkinter
- **PDF 처리:** pypdf 4.0.1
- **패키징:** pyinstaller 6.3.0

## 주의사항

- 최소 2개 이상의 PDF 파일이 필요합니다.
- 암호화된 PDF 파일은 병합이 제한될 수 있습니다.
- 대용량 PDF 파일 병합 시 시간이 소요될 수 있습니다.

## 향후 개선 계획

- [ ] 드래그 앤 드롭으로 파일 순서 조정
- [ ] PDF 미리보기 기능
- [ ] 병합 후 자동 열기 옵션
- [ ] 페이지 범위 선택 병합
- [ ] 다국어 지원 (영어)

## 라이선스

MIT License

## 문의

이슈가 있거나 개선 사항이 있다면 자유롭게 제안해주세요.

