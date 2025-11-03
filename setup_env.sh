#!/bin/bash
# macOS/Linux용 가상환경 설정 스크립트

echo "=========================================="
echo "PDF 병합 프로그램 - 환경 설정"
echo "=========================================="

# Python 버전 확인
echo ""
echo "Python 버전 확인..."
python3 --version

# 가상환경 생성
echo ""
echo "가상환경 생성 중..."
python3 -m venv venv

# 가상환경 활성화
echo "가상환경 활성화..."
source venv/bin/activate

# 패키지 설치
echo ""
echo "필수 패키지 설치 중..."
pip install --upgrade pip
pip install -r requirements.txt

# reportlab 설치 (테스트용)
echo ""
echo "테스트 도구 설치 중..."
pip install reportlab

echo ""
echo "=========================================="
echo "✅ 설치 완료!"
echo "=========================================="
echo ""
echo "실행 방법:"
echo "  1. 가상환경 활성화: source venv/bin/activate"
echo "  2. 프로그램 실행: python main.py"
echo "  3. 테스트 실행: python test_merge.py"
echo ""

