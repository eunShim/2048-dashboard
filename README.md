# 🎮 2048 대시보드 (Streamlit)

색상 타일 보드 + 점수/최고점/이동 횟수 통계 카드를 갖춘 2048 게임 대시보드입니다.

## 로컬 실행

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

브라우저에서 `http://localhost:8501` 이 자동으로 열립니다.

## 무료 배포 (Streamlit Community Cloud)

1. 이 폴더를 GitHub 저장소에 push 합니다.
   ```bash
   git init
   git add streamlit_app.py requirements.txt README_2048.md
   git commit -m "2048 Streamlit dashboard"
   git branch -M main
   git remote add origin https://github.com/<사용자명>/<저장소명>.git
   git push -u origin main
   ```
2. https://share.streamlit.io 접속 → GitHub 로그인
3. **New app** → 저장소 / 브랜치(`main`) / 메인 파일(`streamlit_app.py`) 선택
4. **Deploy** 클릭 → 1~2분 뒤 `https://<앱이름>.streamlit.app` 공개 URL 발급

> 무료 플랜으로 공개 URL과 자동 재배포(push 시)까지 모두 제공됩니다.

## 조작법

- 화면의 ⬆️ ⬅️ ⬇️ ➡️ 버튼으로 타일 이동
- 🔄 새 게임 버튼으로 리셋
- 2048 타일을 만들면 승리, 더 움직일 수 없으면 게임 오버
