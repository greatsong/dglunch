# 두근두근 급식실 · 학생용 웹 교재

고등학교 정보 8차시 「두근두근 급식실」 학생용 웹 교재입니다.

- 1~4차시(공통): 문제 정의와 첫 웹 앱 공개(index.html 한 파일 + GitHub Pages) → 바이브 코딩 → 나이스 급식 API → 구글 시트 저장
- 5~8차시(팀 프로젝트): 여러 페이지 앱·GitHub Pages·린 스타트업으로 시작 → 만들기 → 다른 모둠이 사용해 보고 고치기 → 시연·제출

주소
- 교재: https://greatsong.github.io/dglunch/
- 차시별 샘플 앱: https://greatsong.github.io/dglunch/samples/
- 학교 나이스 코드 찾기: https://greatsong.github.io/dglunch/#school (학교를 여러 곳 담으면 프롬프트, 자바스크립트 코드, 시트용 표를 만들어 줍니다)
- 학생 앱: 저장소에 `index.html` 한 파일(HTML · CSS · 자바스크립트)만 두고 GitHub Pages를 켠다. 파이썬 · Streamlit은 쓰지 않는다(2026-12-21)
- 하트 투표: [오늘 메뉴](https://greatsong.github.io/screens/vote.html?view=today) · [이번 주 메뉴](https://greatsong.github.io/screens/vote.html?view=week) (screens 프로젝트와 같은 데이터)

만드는 법
- 빌드 없는 정적 사이트입니다. 2~8차시는 `python3 tools/build_pages.py`, 1차시 단계별 안내는 `python3 tools/lesson01_guide.py`, 샘플 앱은 `python3 tools/build_samples.py`로 다시 만듭니다.
- `examples/`의 `index.html`은 브라우저에서 실행을 확인했습니다(나이스는 실제 API). 구글 시트 코드는 `examples/sheet/mock_test.js`(모의 시트)와 `mock_server.py`(모의 웹 앱)로 확인했습니다.
- 설계: `DESIGN.md`

라이선스와 가져가 쓰기
- 코드는 MIT, 교재와 캐릭터 그림·발표 자료는 CC BY-NC-SA 4.0입니다. 적용 범위는 `LICENSE-CONTENT.md`에 있습니다.
- 다른 학교에서 사용할 때는 이 저장소를 포크해 주세요. 원본과 연결이 남아 서로 고친 내용을 참고할 수 있습니다.
- 학교에 맞게 바꾸는 방법은 함께 자라기 커뮤니티 허브(https://informatics-hub.github.io/hub/)의 「우리 학교 급식으로 두근두근 급식실 바꾸기」 노트에 있습니다.
- 수업에 사용한 뒤 허브 노트에 🚀와 짧은 후기를 남겨 주시면 교재를 고치는 데 반영하겠습니다.

## AI 리터러시 연계판

- [8차시 학생용 교재](https://greatsong.github.io/dglunch/ai/) · [사용 약속과 평가](https://greatsong.github.io/dglunch/ai/guide.html) · [화이트보드 활동지](https://greatsong.github.io/dglunch/ai/whiteboard.pdf)
- 1~4차시에는 AI와 각자의 예상을 기록한 뒤 메뉴 수와 중복 기록에 따라 집계를 바꾸고, 이름 없이 다시 조사한 요일 선택 결과와 비교합니다. 5차시에는 화이트보드에서 문제를 정하고 7차시에는 처음 예상과 관찰을 비교합니다. 8차시에는 사용자를 위한 핵심 가치와 핵심 아이디어를 화이트보드로 먼저 설명하고 시연합니다.
- 학생이 쓴 개인 기록은 서버에 전송하지 않습니다. 텍스트 파일은 본인 기기에 직접 내려받습니다. 오늘의 체크 상태만 해당 브라우저에 남습니다. 실제 시트와 공개 실습은 학교의 허용 범위에서만 진행합니다.
- 기존 교재를 갱신한 뒤 `python3 tools/build_ai.py`로 연계판을 다시 만듭니다. 원고는 이 스크립트, 추가 스타일과 상호작용은 `ai/literacy.css`와 `ai/literacy.js`에 있습니다. 활동지 원본은 `ai/whiteboard.pdf`입니다.
