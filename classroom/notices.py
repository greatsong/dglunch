"""1학년 2반 안내문(2026-12-01) 형식을 따른 차시별 클래스룸 안내문 8개. classroom/notices/N.txt 와 안내문.md 를 만든다."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BOOK = "https://greatsong.github.io/dglunch/"
SURVEY = {1: "2QDLMHB8GqdFupDz8", 2: "u3Ub2RvEdQFxGb3Y8", 3: "tMWKpNX1X8LRnD3LA", 4: "HpUJQHfNjB73fqJ17",
          5: "qPmPWewBG1pT2uPQA", 6: "McUtcVGXq3LR37BWA", 7: "U7ToRhh6Q4HoYzP77", 8: "mMUD72wmrLfyLrVD8"}

TOOLS = """[웹앱 개발용 도구]
- https://github.com/ * 가입은 깃허브 하나만 해요(앱 주소는 GitHub Pages로 만들어요)

[생성형 AI 도구]
- https://chatgpt.com/
- https://claude.com/
- https://gemini.google.com/
- https://danggok-ai.vercel.app/"""

PREVIEW = """[프로젝트 결과물 미리보기]
- 오늘 메뉴: https://greatsong.github.io/screens/vote.html?view=today
- 이번 주 메뉴(월~금): https://greatsong.github.io/screens/vote.html?view=week
- 차시별 샘플 앱: https://greatsong.github.io/dglunch/samples/"""

LESSONS = [
    (1, "이 데이터가 있다면 우리가 어떤 문제를 해결할 수 있을까?",
     ["급식 데이터로 해결할 수 있는 문제를 질문으로 만들 수 있다.", "깃헙에서 코드를 만들 수 있다.", "GitHub Pages로 나만의 스트림릿 웹앱을 공개할 수 있다."],
     ["1) 오늘 메뉴, 이번 주 메뉴에 하트 보내기",
      "2) 나이스 급식 API에서 당곡고 급식 데이터 살펴보기(교재 2절 링크)",
      "3) 이 데이터가 있다면 우리가 어떤 문제를 해결할 수 있을까? 급식 데이터에 대한 질문 만들어 댓글로 공유하기",
      "4) 깃헙 가입하기(교재 4절에 단계별 화면이 있어요)",
      "5) 깃헙 저장소 lunch-app/main.py",
      "import streamlit as st",
      "st.title(\"두근두근 급식실\")",
      "st.write(\"오늘 우리 학교 점심\")",
      "같은 저장소에 index.html 넣기(교재 5절 상자에서 복사, 고치지 않음)",
      "Settings → Pages → main · / (root) → Save, 1~2분 뒤 Visit site"],
     ["급식 데이터에 대한 내 질문 한 문장", "내가 만든 웹앱 URL(…github.io/lunch-app/)"]),
    (2, "바이브 코딩으로 하트 투표 앱 만들기",
     ["프롬프트 기본 포맷으로 AI에게 원하는 앱을 주문할 수 있다.", "AI가 만든 코드로 내 웹앱을 고쳐 다시 배포할 수 있다."],
     ["1) 프롬프트 기본 포맷 알아보기([역할] [맥락] [작업] [제약] [출력])",
      "2) 교재의 ① 프롬프트로 오늘 메뉴 하트 투표 앱 주문하기",
      "3) 깃헙 main.py를 AI가 준 코드로 바꾸고 커밋하기",
      "4) ③ 개선 프롬프트로 메뉴 그림 더하기, 다시 배포하기"],
     ["오늘 수업 내용으로 응용한 점 한 줄 + 메뉴 그림이 들어간 하트 투표 웹앱 URL"]),
    (3, "API로 우리 학교 급식 불러오기",
     ["나이스 급식 API의 요청 주소를 읽고 응답을 확인할 수 있다.", "내 웹앱에서 우리 학교 급식 데이터를 불러올 수 있다."],
     ["1) 요청 주소 읽기, 브라우저로 응답 열기(DDISH_NM 찾기)",
      "2) requirements.txt 만들기: requests",
      "3) 앱에서 원본 JSON 보기 → 오늘 메뉴 꺼내기",
      "4) 문서를 붙인 프롬프트로 날짜별 급식 화면 만들기",
      "5) 최근 4주 동안 자주 나온 메뉴 화면 만들기"],
     ["오늘 수업 내용으로 응용한 점 한 줄 + 자주 나온 메뉴 화면이 보이는 웹앱 URL"]),
    (4, "구글 시트에 하트 저장하기",
     ["구글 시트와 Apps Script로 데이터를 저장하는 웹 앱을 만들 수 있다.", "웹 앱 주소를 내 앱 코드에 넣어 사용할 수 있다."],
     ["1) sheets.new로 새 시트 만들기, A1 시각 / B1 날짜 / C1 메뉴",
      "2) 확장 프로그램 → Apps Script에 교재 코드 붙여 넣기 → 웹 앱으로 배포(모든 사용자)",
      "3) 중간 점검 주소 두 개 열어 보기",
      "4) main.py 맨 위에 SHEET_URL = \"…/exec\" 한 줄 넣기(시트에는 이름·학번 저장 안 함)",
      "5) 하트가 시트에 저장되는 앱 주문하고 배포하기"],
     ["오늘 수업 내용으로 응용한 점 한 줄 + 하트가 시트에 저장되는 웹앱 URL"]),
    (5, "여러 페이지 앱과 프로젝트 시작",
     ["pages 폴더로 여러 페이지 웹앱을 만들 수 있다.", "HTML 소개 페이지를 만들어 공개할 수 있다.", "팀의 문제를 정의하고 MVP를 정할 수 있다."],
     ["1) lunch-app에 pages/1_날짜별_급식.py, pages/2_자주_나온_메뉴.py 만들기",
      "2) about.html 소개 페이지 만들기",
      "3) 린 스타트업: 문제 정의 → 만들기 → 사용해 보기 → 고치기 → 발표",
      "4) 모둠·갈래·맡은 일 정하기",
      "5) 팀 주제 정하기, MVP와 종이 시안 두 장"],
     ["팀 주제 한 줄: 우리 팀은 (누가) (언제) (무엇을) 하도록 돕는다.", "오늘 수업 내용으로 응용한 점 한 줄 + 소개 페이지 URL(…/about.html)"]),
    (6, "팀 앱 만들기",
     ["팀 저장소와 팀 시트로 팀 웹앱을 공개할 수 있다.", "참가 코드로 한 사람이 한 번만 제출하게 할 수 있다."],
     ["1) 팀 저장소 만들고 팀원 초대(Settings → Collaborators), index.html 넣고 Pages 켜기",
      "2) 팀 시트 만들기, makeCodes로 참가 코드 30개",
      "3) 갈래별 기본 예제를 main.py로, 맨 위 SHEET_URL에 팀 시트 주소 넣기",
      "4) 우리 팀 기능 붙이기",
      "5) 같은 참가 코드로 두 번 제출해 보기"],
     ["오늘 수업 내용으로 응용한 점 한 줄 + 팀 웹앱 URL(저장소 담당 한 명)"]),
    (7, "다른 모둠과 앱 시험하고 고치기",
     ["다른 모둠이 사용한 결과로 멈춘 곳을 찾아 고칠 수 있다."],
     ["1) 과제 카드 만들기(앱 주소, 과제 한 줄, 시연용 참가 코드)",
      "2) 짝 모둠과 바꾸어 사용해 보기",
      "3) 가장 먼저 멈춘 곳 하나 기록하기",
      "4) 오류 수정 프롬프트로 고치고, 같은 입력으로 다시 실행하기"],
     ["오늘 고친 점 한 줄 + 고친 팀 웹앱 URL(저장소 담당 한 명)"]),
    (8, "팀 앱 시연과 제출",
     ["우리 팀 웹앱을 시연하고 제출할 수 있다.", "프로젝트 전체를 돌아보며 회고할 수 있다."],
     ["1) 발표 첫 문장 다듬기",
      "2) 짝 모둠과 시연하기(사람과 상황 → 예시 입력 → 앱이 한 일)",
      "3) 제출하기",
      "4) 프로젝트 회고: 프로젝트 보고서 작성하기(아래 링크)"],
     ["팀 이름 / 웹앱 URL / 저장소 URL / 시연 입력 / 맡은 일(누가 무엇을)"]),
]


def title(n, t):
    return f"[두근두근 급식실] {n}차시 · {t}"


def body(n, t, goals, steps, submit):
    prep = ["[수업 준비 안내]", "0. 번호대로 앉아 주세요! PC가 잘 안되면 디벗을 지금 바로 가지러 다녀오세요!(3분 컷)"]
    if n == 1:
        prep.append("1. 수업을 위한 준비: 가입이 안된 친구들은 가입을 꼭 해 주세요!")
        tools = TOOLS
    else:
        prep.append("1. 수업을 위한 준비: 깃헙, 생성형 AI 도구에 미리 로그인해 주세요!")
        tools = TOOLS.replace(" * 가입은 깃허브 하나만 해요(앱 주소는 GitHub Pages로 만들어요)", "")
    parts = [
        "\n".join(prep), tools, PREVIEW,
        "[수업 안내]\n0. 학습목표\n" + "\n".join("- " + g for g in goals),
        "1. 수업내용 (교재: " + BOOK + f"lesson0{n}.html)\n" + "\n".join(steps),
        "2. 댓글로 제출하기\n" + "\n".join("- " + s for s in submit),
        ("[프로젝트 회고] 프로젝트 보고서\nhttps://forms.gle/TEzF3MMiygbpnenR8" if n == 8 else "[수업 소감 설문] 수업 끝 3분\nhttps://forms.gle/" + SURVEY[n]),
    ]
    return "\n\n".join(parts)


out = ROOT / "notices"
out.mkdir(exist_ok=True)
md = ["# 두근두근 급식실 · 차시별 구글 클래스룸 안내문", "", "1학년 2반 안내문(2026-12-01)의 형식을 따랐습니다. 클래스룸 1학년 1반에 과제로 임시 저장합니다.", ""]
for n, t, g, s, sub in LESSONS:
    text = body(n, t, g, s, sub)
    (out / f"{n}.txt").write_text(title(n, t) + "\n" + text, encoding="utf-8")
    md += [f"## {title(n, t)}", "", "```", text, "```", ""]
(ROOT / "안내문.md").write_text("\n".join(md), encoding="utf-8")
print("안내문 8개")
