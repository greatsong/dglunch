# 두근두근 급식실 · 학생용 웹 교재

고등학교 정보 8차시 「두근두근 급식실」 학생용 웹 교재입니다.

- 1~4차시(공통): 문제 정의와 첫 Streamlit 배포 → 바이브 코딩 → 나이스 급식 API → 구글 시트 저장
- 5~8차시(팀 프로젝트): 여러 페이지 앱·GitHub Pages·린 스타트업으로 시작 → 만들기 → 다른 모둠이 사용해 보고 고치기 → 시연·제출

주소
- 교재: https://greatsong.github.io/dglunch/
- 차시별 샘플 앱(stlite): https://greatsong.github.io/dglunch/samples/
- 하트 투표: [오늘 메뉴](https://greatsong.github.io/screens/vote.html?view=today) · [이번 주 메뉴](https://greatsong.github.io/screens/vote.html?view=week) (screens 프로젝트와 같은 데이터)

만드는 법
- 빌드 없는 정적 사이트입니다. 2~8차시는 `python3 tools/build_pages.py`, 1차시 단계별 안내는 `python3 tools/lesson01_guide.py`, 샘플 앱은 `python3 tools/build_samples.py`로 다시 만듭니다.
- `examples/`의 코드는 Streamlit AppTest로 실행을 확인했습니다. 구글 시트 코드는 `examples/sheet/mock_test.js`(모의 시트)와 `mock_server.py`(모의 웹 앱)로 확인했습니다.
- 설계: `DESIGN.md`
