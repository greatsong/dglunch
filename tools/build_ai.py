"""Build the AI literacy edition after the regular dglunch pages. No dependencies."""
from pathlib import Path
from html import escape
import re

root = Path(__file__).resolve().parents[1]
out = root / 'ai'
out.mkdir(exist_ok=True)
student = 'https://www.moe.go.kr/sn3hcv/doc.html?fn=f63e1c132ff43666cb02f3a7df5df1c8&amp;rs=/upload/synap/202612/'
teacher = 'https://www.moe.go.kr/sn3hcv/doc.html?fn=19ff6b02e44f78d8ad4960110a45fe38&amp;rs=/upload/synap/202612/'
api = 'https://open.neis.go.kr/hub/mealServiceDietInfo?Type=json&amp;ATPT_OFCDC_SC_CODE=B10&amp;SD_SCHUL_CODE=7010073&amp;MMEAL_SC_CODE=2&amp;MLSV_YMD='
photo = 'https://donghwa.hs.kr/bbs/board.php?bo_table=gup_01&amp;wr_id=3115'
guide = '<a href="whiteboard.pdf" target="_blank" rel="noopener">화이트보드 활동지 PDF ↗</a>'

# 제목 · 오늘 할 일 · 개인 기록 · 오늘의 체크 · 학생용 가이드 쪽수
units = [
 ('AI는 오늘 우리 학교 급식을 알까?', '두 AI의 답을 원문과 대조하고, 우리 학교 하트 투표에서 질문을 찾습니다.', 'AI의 답 중 믿기로 한 부분과 보류한 부분은? 어떤 자료를 직접 봤나요?', '메뉴, 열량, 사진의 출처를 각각 확인했습니다.', '6~10, 17'),
 ('말로 만드는 하트 투표 앱', '버튼의 동작을 먼저 정하고, AI와 만든 앱에 공개해도 되는 그림을 붙입니다.', '어떤 도구에 무엇을 부탁했나요? AI 제안 중 채택하거나 바꾼 부분과 이유를 쓰세요.', '내가 정한 동작을 시험하고 그림의 출처와 이용 조건을 확인했습니다.', '10~11, 16, 22~23'),
 ('나이스에서 급식표를 직접 가져오자', '날짜를 바꿔 급식 원본과 앱을 비교하고, 조회에 실패했을 때의 안내를 고릅니다.', '직접 조회한 날짜와 결과는? 검색 실패와 미등록을 앱에서 어떻게 구별하겠어요?', '같은 날짜의 원본과 화면을 맞춰 보고 숫자가 뜻하는 바를 설명했습니다.', '7~8, 17'),
 ('하트 세 개면 세 명이 좋아한 걸까?', '시트에 하트를 저장하고, 기록 한 줄로 알 수 있는 범위를 따져 봅니다.', '어떤 정보를 빼고도 필요한 기능을 만들었나요? 시트 세 줄로 알 수 없는 것은?', '하트 수와 사람 수를 구별하고, 개인정보 없이 저장을 시험했습니다.', '10~11, 27~28'),
 ('화이트보드로 우리 팀 문제 정의하기', '친구 세 명에게 물어본 뒤, 화면을 닫고 화이트보드에 문제와 성공 기준을 그립니다.', '우리가 들은 사실과 우리 팀의 추측은 어떻게 달랐나요? 내가 제안한 기준은?', 'AI를 열기 전에 화이트보드로 문제를 설명하고 첫 예상을 남겼습니다.', '10, 16~17'),
 ('우리 팀의 아이디어를 앱으로', '첫 판서의 아이디어를 구현하고 정상 입력과 예외 입력을 비교합니다.', '내가 정한 규칙과 직접 시험한 반례는? AI가 만든 부분을 어떻게 확인했나요?', '정상 입력과 예상이 빗나갈 만한 입력을 직접 시험했습니다.', '16~17, 22~23'),
 ('친구가 멈춘 곳에서 다시 생각하기', '우리 팀은 설명을 멈추고, 친구가 실제로 한 행동과 첫 예상을 비교합니다.', '친구가 어떻게 행동했나요? 유지하거나 바꾼 이유와 다시 시험한 결과를 쓰세요.', '친구가 실제로 한 행동을 근거로 다음 결정을 내렸습니다.', '8~10, 29~30'),
 ('핵심 가치와 핵심 아이디어', '화이트보드로 두 가지를 먼저 설명하고, 사용자에게 변화가 생기는 장면을 시연합니다.', '내가 내린 결정 하나와 근거를 쓰세요. 이제 AI를 닫아도 혼자 할 수 있는 일은?', '화이트보드 설명 뒤 시연하고, 개인별로 새 조건을 풀었습니다.', '22~23, 29, 34~35')
]

def link(href,label):
    return f'<a href="{href}" target="_blank" rel="noopener">{label} ↗</a>'

def note(title,body):
    return f'<div class="callout"><div class="h">{title}</div>{body}</div>'

def reveal(title,body):
    return f'<details class="glossary"><summary>{title}</summary><div class="answer">{body}</div></details>'

def code(title,s):
    return f'<div class="codewrap prompt"><span class="label">{title}</span><pre>{escape(s)}</pre></div>'

def choices(q,opts):
    buttons = ''.join(f'<button type="button" aria-pressed="false" data-why="{escape(why,quote=True)}">{a}</button>' for a,why in opts)
    return f'<fieldset class="decide"><legend>{q}</legend>{buttons}<output aria-live="polite">하나를 골라 이유를 확인하세요.</output></fieldset>'

def board(items):
    return '<div class="board">' + ''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a,b in items) + '</div>'

def head(title):
    template=(root/'lesson08.html').read_text().split('<main>')[0]
    return re.sub(r'<title>.*?</title>',f'<title>{title} · 두근두근 급식실</title>',template)+'<main>'

def write(name,page):
    page=page.replace('"assets/','"../assets/').replace('"samples/','"../samples/').replace('"advanced.html','"../advanced.html')
    page=page.replace('</head>', '<link rel="stylesheet" href="literacy.css">\n</head>')
    page=page.replace('</body>', '<script src="literacy.js"></script>\n</body>')
    page=page.replace('>학생용</span>', '>AI 리터러시</span>')
    page=page.replace('두근두근 급식실 · 학생용 웹 교재','두근두근 급식실 · AI 리터러시')
    (out/name).write_text(re.sub(r'(?m)^[ \t]+$', '', page))

tail='</main></div><footer class="foot">두근두근 급식실 · AI 리터러시</footer></body></html>'

index=head('바이브 코딩으로 배우는 AI 리터러시').replace('href="index.html">← 목차','href="../index.html">기존 교재')
index+='''
<div class="cover"><div><span class="eyebrow">고등학교 정보 · 8차시</span>
<h1>두근두근 <span class="a">급식실</span></h1><div class="under"></div>
<p class="lead">우리 학교 급식 앱을 만들며<br>AI와 함께 일하는 법을 배웁니다.</p></div>
<img width="144" height="144" src="assets/img/dugeun.webp" alt=""></div>
<div class="opener"><b>“오늘 당곡고등학교 급식 메뉴를 알려 줘.”</b>
<p>메뉴는 다 맞았는데, 사진 속 쿨피스는 어디서 왔을까요?</p>
<a class="go" href="lesson01.html#compare">1차시 실험 시작하기 →</a></div>
<nav class="jump" aria-label="바로 가기"><a href="#team">모둠 프로젝트</a><a href="whiteboard.pdf">화이트보드 활동지</a><a href="guide.html">AI 사용 약속과 평가</a><a href="../index.html#school">학교 코드 찾기</a></nav>
<p class="steps">혼자 생각하기 → AI와 만들기 → 직접 검증하기 → AI를 닫고 설명하기 → 새 상황에 적용하기</p>'''
for i,(title,goal,*_) in enumerate(units,1):
    if i in (1,5):
        index+=('<h2 id="common">공통 · 내 앱 만들기</h2>' if i==1 else '<h2 id="team">모둠 프로젝트 · 친구의 문제 해결하기</h2>')
    index+=f'<a class="unit" href="lesson{i:02}.html"><span>{i}차시</span><div><b>{title}</b><small>{goal}</small></div></a>'
write('index.html',index+f'<p class="mini-note">교육부·과학기술정보통신부 『학교에서의 안전한 생성형 AI 활용 가이드』의 실천 목표를 수업에 적용했습니다. <a href="guide.html#sources">근거와 쪽수</a></p>'+tail)

page=head('AI 사용 약속과 평가')+'''
<span class="eyebrow">시작 전에 · 학생과 선생님이 함께</span>
<h1>어디까지 <span class="a">AI와 함께할까요?</span></h1><div class="under"></div>
<p>학교에서 허용한 도구와 과제별 안내를 먼저 확인합니다. 이용 연령과 보호자 동의 조건, 대화의 학습 활용·저장·삭제 설정은 선생님과 살펴봅니다. 계정을 쓸 수 없으면 교재의 답변과 예시 코드를 사용합니다.</p>
<div class="make-banner"><div class="t">🎯 우리가 직접 보여 줄 일</div>
<ul><li>누가 언제 어려웠는지 묻고, 성공을 판단할 기준을 먼저 정합니다.</li><li>시안을 만든 뒤 허용된 범위에서 구현과 오류 설명을 AI에 부탁합니다. 직접 작성하는 평가 부분은 혼자 합니다.</li><li>실제 결과를 확인하고, 두 번의 판서와 새 상황 적용은 AI를 닫고 합니다.</li></ul></div>
<h2>각자 어떻게 배움을 보여 줄까요?</h2>
<p>첫 예상과 관찰한 사실이 어떻게 달랐나요? 어떤 근거로 결정을 유지하거나 바꿨나요? 달라진 조건에도 그 결정이 유효할까요?</p>
<p>실습용 계정이나 공개 권한이 없을 때는 로컬 파일과 모의 시트로 확인하고 선생님이 안내한 대체 방법으로 제출합니다. 선생님은 팀의 시연과 각자의 기록을 함께 보고 필요하면 짧게 묻습니다. 말이나 글, 그림으로 설명할 수 있습니다. 친구의 개인정보, 실제 참가 코드, 공개되지 않은 평가 자료는 AI에 입력하지 않습니다.</p>
<h2>여섯 가지 실천 목표</h2>'''
for k,n,s in [('인간 주도성',5,'친구의 말과 내 짐작을 나누고 첫 판서를 직접 합니다.'),('개인정보·데이터 관리',4,'실명과 학번이 없어도 되는지 살핍니다.'),('비판적 검증',3,'학교·날짜·끼니를 맞춰 원문을 읽습니다.'),('정직하고 투명한 사용',6,'도구, 요청, 반영한 것과 직접 바꾼 것을 남깁니다.'),('저작권·초상권 존중',2,'그림의 출처와 이용 조건, 인물의 허락을 확인합니다.'),('다양성 존중과 안전',7,'선택에서 빠진 사람을 찾고, 노출 사고에 대처합니다.')]:
    page+=f'<a class="unit" href="lesson{n:02}.html"><span>{n}차시</span><div><b>{k}</b><small>{s}</small></div></a>'
page+=f'''<h2 id="sources">어디에서 가져왔나요?</h2>
<p>교육부·과학기술정보통신부 『학교에서의 안전한 생성형 AI 활용 가이드』</p>
<ul><li>{link(student,'중·고등학생용')} 6~11쪽 작동 원리와 실천 목표, 16~17쪽 검증, 22~23쪽 사용 표기, 27~31쪽 안전, 34~35쪽 자기점검</li>
<li>{link(teacher,'교사용')} 5쪽 가이드의 성격, 24~26쪽 사용 기준, 31~35쪽 핵심 수행과 평가 안내</li></ul>
<p class="mini-note">다섯 단계, 두 번의 화이트보드와 발표 순서는 이 프로젝트의 수업 설계입니다. 평가는 교과 성취기준과 학교 평가계획에 맞춰 안내합니다.</p>
<p><a class="go" href="lesson01.html">1차시 시작하기 →</a></p>'''
write('guide.html',page+tail)

compare=f'''<h2 id="compare">첫 질문 · 오늘 급식은 뭘까?</h2>
<p>먼저 어제 본 급식표나 기억나는 메뉴를 한 가지 적어 보세요. <a href="guide.html">AI 사용 약속</a>을 확인하고, 허용된 도구에 아래 질문만 해 봅니다. 계정 없이도 아래 실험에 참여할 수 있어요.</p>
{code('첫 질문','오늘 당곡고등학교 급식 메뉴를 알려 줘.')}
<h3>2026년 12월 30일에 같은 질문을 했습니다</h3>
<p class="mini-note">ChatGPT 비로그인 웹과 Gemini 임시 채팅에서 한 번씩 받은 답의 요약입니다. 두 서비스는 웹 출처를 표시했습니다. 나이스 API를 직접 호출했는지는 알 수 없습니다.</p>
{board([('ChatGPT','후리가케밥(소), 미니 온메밀, 꼬들단무지무침, 떡볶이(부찬), 고구마튀김, 배추김치, 녹차아이스크림<br><b>836.7 kcal</b><br>'+link(photo,'답변 속 급식 사진의 출처')),('Gemini','공개 검색에서 그날 메뉴를 찾지 못했습니다. 겨울방학이거나 자료가 등록되지 않았을 수 있다고 했습니다.<br>교육청 B10 · 학교 7010073')])}
<p>메뉴, 열량, 사진을 나눠 판단하세요. 사진 게시물의 학교와 날짜를 확인하고 {link(api+'20261230','같은 날의 나이스 원문')}에서 <code>DDISH_NM</code>과 <code>CAL_INFO</code>를 찾아봅니다.</p>'''
compare+=choices('앱에 어떤 내용을 올리겠어요?',[
('사진까지 모두','사진 게시물의 학교 이름과 날짜를 다시 보세요. 음식이 비슷해도 같은 날의 식판일까요?'),
('원문과 맞는 메뉴만','메뉴 7개는 일치합니다. 사진과 열량까지 믿을 수 있는지는 별도로 판단해야 합니다.'),
('급식이 없다고 표시','검색으로 찾지 못했어도 공식 원문에는 식단이 있습니다. 학교가 급식을 하지 않았다는 뜻일까요?')])
compare+=reveal('직접 대조한 결과 펼치기',f'''<p>나이스에는 메뉴 7개와 <b>836.0 kcal</b>가 있었습니다. 사진은 <b>2024년 8월 28일 동화고</b> 게시물입니다. 사진의 쿨피스는 당곡고 메뉴에 없었습니다. 수치 차이의 원인은 확인하지 못했습니다.</p>
<p>‘내일’로 바꾸자 두 서비스 모두 메뉴를 확인하지 못했습니다. {link(api+'20261231','12월 31일 나이스 응답')}은 INFO-200이었어요. 데이터가 없다는 사실만으로 급식 미운영을 단정할 수 있을까요?</p>''')
compare+=note('생성, 검색, 조회는 어떻게 다를까?','언어 모델은 배운 패턴으로 다음에 올 말 조각을 예측합니다. 그럴듯한 오류도 생깁니다. 검색은 관련 문서를 찾고, 급식 API는 학교와 날짜 등 지정한 조건의 기록을 돌려줍니다. 검색한 답도 링크를 직접 열어 확인하세요.')

verify=f'''<section class="lab" id="lookup"><h3>같은 학교, 다른 날짜</h3>
<p>12월 30일과 31일을 번갈아 조회하세요. 메뉴가 보이지 않을 때도 응답을 확인합니다.</p>
<label>당곡고 중식 <input id="day" type="date" value="2026-12-30" min="2000-01-01" max="2099-12-31" required></label>
<button type="button" id="readMeal">나이스 조회</button> <a id="source" href="{api}20261230" target="_blank" rel="noopener">원문 열기 ↗</a>
<p id="meal" role="status">버튼을 누르면 나이스에서 직접 조회합니다.</p>
{reveal('연결이 안 될 때 · 실험 당시의 기록','2026년 12월 30일에 확인한 결과입니다. 30일에는 메뉴 7개와 836.0 kcal가 있었고 31일에는 INFO-200이 왔습니다.')}
</section>'''
def simulator(n):
    return f'''<section class="lab" id="experiment" data-rule="{n}"><h3>표가 몇 줄 남을까? · 모의 시트</h3>
<p>같은 날 같은 학생이 제육볶음, 제육볶음, 딸기를 차례로 고릅니다. {'세 번의 반응을 모두 저장합니다.' if n==4 else '같은 코드로 하루 한 번만 저장합니다.'} 먼저 줄 수를 예상하세요.</p>
<button type="button" data-vote="A">A · 제육볶음</button> <button type="button" data-vote="A">A · 딸기</button> <button type="button" data-vote="B">B · 딸기</button> <button type="button" class="clear">비우기</button>
<p role="status">시트가 비어 있습니다. A와 B는 연습용 표시입니다.</p><ol></ol>
<p class="mini-note">여기에서 누른 표는 전송되지 않습니다. {'세 줄만 보고 몇 사람이 눌렀는지 알 수 있을까요?' if n==4 else '다른 코드로 투표한 뒤 실제 연습용 팀 시트와 비교하세요. 코드 수가 곧 사람 수일까요?'}</p></section>'''

first=f'''<p><b>필수 · 기기와 AI를 닫습니다.</b> 모둠원이 돌아가며 화이트보드에 씁니다. 학생을 알아볼 수 있는 말은 빼고 모둠에서 실제 들은 내용만 사용합니다. {guide}</p>'''
first+=board([('① 사람과 상황','누가 언제 곤란했나요? 한 컷으로 그리세요.'),('② 문제','사용자가 하려던 일은? 들은 말과 우리 짐작을 구분하세요.'),('③ 바라는 변화','무엇이 쉬워져야 할까요? 도울 방법 한 가지를 그리세요.'),('④ 성공 기준','친구 몇 명 중 몇 명이 설명 없이 어떤 행동을 할까요?')])
first+=note('짝이 우리 문제를 한 문장으로 다시 말하면','다르게 이해한 부분은 고치고, 첫 판서와 예상을 모둠 기록으로 남깁니다. 7차시에 같은 기준으로 비교합니다. 종이 시안까지 완성한 뒤 AI를 엽니다.')

final=f'''<h2 id="s1">1. 화이트보드로 먼저 설명하기</h2>
<p><b>필수 · AI와 앱 화면을 닫습니다.</b> 5차시 판서와 7차시 기록을 살펴보고 화이트보드를 둘로 나눕니다. 각 칸에 한 문장이나 그림을 남긴 뒤, 자기 말로 설명하세요. {guide}</p>'''
final+=board([('핵심 가치','누구에게 어떤 변화를 주고 싶었나요?<br>“우리 팀은 ___가 이제 ___할 수 있길 바랍니다.”'),('핵심 아이디어','어떤 발상으로 그 변화를 만드나요?<br>“그래서 우리는 ___하는 방법을 생각했습니다.”')])
final+='<p>어떤 관찰이 그 생각을 뒷받침하나요? 처음 생각이 달라졌다면 그 이유를 한 가지 덧붙이세요.</p>'
final+=reveal('식단 팀의 화이트보드 · 가상 발표 예시','''<p><b>핵심 가치</b>　반찬 이름이 떠오르지 않아도 자기 취향을 표현할 수 있으면 좋겠어요.</p>
<p><b>핵심 아이디어</b>　두 가지씩 보여 주고 더 먹고 싶은 반찬을 고르게 했어요. 한 친구가 둘 다 싫다고 해서 ‘둘 다 안 고르기’도 넣었어요.</p>
<p>이 예시는 가상입니다. 여러분의 발표에는 직접 보고 들은 사실만 쓰세요.</p>''')
final+='''<h2 id="s2">2. 그 가치를 보여 주는 한 장면 시연하기</h2>
<ol><li>판서 설명을 마친 뒤 앱을 엽니다. 사용자에게 변화가 생기는 장면을 하나 고릅니다.</li>
<li>친구에게 직접 해 보게 합니다. 예컨대 두 반찬 모두 싫을 때 건너뛰고 표가 늘지 않았는지 확인합니다.</li>
<li>짝 모둠이 답합니다. “어느 장면이 도움이 되었나요? 아직 어려운 점은요?” 역할을 바꿉니다.</li></ol>
<p class="ok">✓ 판서 설명 2분 → 시연 1분 → 짝의 피드백 1분</p>
<h2 id="s3">3. 팀 기록 제출하기</h2>'''
final+=code('클래스룸 과제에 제출','팀 이름 / 앱 주소 / 저장소 주소\n핵심 가치와 핵심 아이디어\n시연한 상황과 결과\n처음 예상과 실제 관찰, 그 뒤의 결정')
final+='''<p>실제 참가 코드와 시트 편집 주소는 제출하지 않습니다. 선생님이 지정한 과제에 제출하세요.</p>
<h2 id="s4">4. 혼자 설명하고 새 조건에 적용하기</h2>
<p>각자 AI를 닫고 내가 내린 결정 하나를 골라 그 근거를 말하거나 글·그림으로 설명합니다. 선생님이 지금 공개하는 새 상황에서 어떤 규칙을 바꾸고 어떤 입력으로 시험할지 적으세요. 예상 결과도 함께 적습니다.</p>
<p>수업 전의 나와 비교하세요. 혼자서 시작하기 어려워진 일이 있다면 다음에는 AI를 언제 열지 정하세요. 도움이 필요하면 선생님이나 믿을 수 있는 어른에게 이야기합니다.</p>
<p>선생님이 안내한 프로젝트 보고서에 내가 맡은 일, 어려움과 해결 과정, 배운 점을 적습니다.</p>'''

def after_heading(page,key,html):
    pattern=f'<h2 id="{key}">[^<]*</h2>'
    page,count=re.subn(pattern,lambda m:m[0]+html,page)
    assert count==1,key
    return page

def journal(i,question,refs):
    return f'''<section class="lab" id="record" data-unit="{i}">
<h3>내가 남길 한 줄</h3>
<label>{question}<textarea rows="3" autocomplete="off" placeholder="내가 확인한 사실과 내 결정을 이어 쓰세요."></textarea></label>
<label>AI를 썼다면 도구 이름 · 주요 요청 · 반영한 부분 · 직접 고친 부분<textarea rows="2" autocomplete="off" placeholder="사용하지 않았다면 그 사실과 직접 한 일을 적으세요."></textarea></label>
<p class="mini-note">이름, 연락처, 참가 코드는 쓰지 마세요. 입력은 전송하거나 자동 저장하지 않습니다. 이동하기 전에 내 기기에 내려받으세요.</p>
<button type="button" id="saveNote">내 기록 내려받기</button> <span role="status"></span></section>
<p class="mini-note">{link(student,'학생용 가이드')} {refs}쪽 · <a href="guide.html">AI 사용 약속과 평가</a></p>'''

for i,(title,goal,question,check,refs) in enumerate(units,1):
    name=f'lesson{i:02}.html'
    html=(root/name).read_text()
    html=re.sub(r'<title>.*?</title>',f'<title>{i}차시 · {title} · 두근두근 급식실</title>',html,count=1)
    html=re.sub(r'<h1>.*?</h1>',f'<h1>{title}</h1>',html,count=1)
    html=re.sub(r'<div class="make-banner">.*?</ul>\s*</div>',f'<div class="make-banner"><div class="t">🎯 오늘 하는 것</div>{goal}</div>',html,count=1,flags=re.S)
    html=html.replace('</nav>', '<a href="#record">내 기록</a></nav>',1)
    if i==1:
        html=html.replace('<a href="#vote">','<a href="#compare">AI 급식 실험</a><a href="#vote">',1).replace('</nav>','</nav>'+compare,1)
    if i==2:
        html=after_heading(html,'s1',note('AI를 열기 전 2분','화면을 종이에 그립니다. 하트를 두 번 누르면 숫자가 어떻게 될까요? 내 생각을 먼저 적고, AI의 제안과 비교해 무엇을 바꿀지 스스로 결정합니다.'))
        html=after_heading(html,'s2',choices('이번 수업에서 AI에 맡길 수 있는 일은?',[
        ('시안을 코드로 옮기기','우리 팀이 그린 시안을 바탕으로 허용된 부분만 구현해 봅니다. 코드 작성 자체가 평가 대상이라면 혼자 작성하세요.'),
        ('인터뷰 답 만들기','실제 친구의 경험이 필요합니다. AI에는 면담 질문을 다듬는 도움만 받으세요.'),
        ('발표 대신 쓰기','우리 팀의 결정과 근거는 직접 설명합니다. 판서와 발표는 AI를 닫고 합니다.')]))
        html=after_heading(html,'s5',choices('인터넷에 공개할 메뉴 그림을 어떻게 고를까요?',[
        ('검색 첫 사진','출처 링크만으로 공개 이용이 허락되지는 않아요. 이용 조건과 사진 속 인물의 허락도 확인하세요.'),
        ('직접 그린 반찬 그림','좋아요. 직접 그린 그림이라고 표시하세요. 다른 사람의 그림이나 얼굴을 넣을 때는 허락을 확인합니다.'),
        ('AI로 만든 예시','도구의 이용 조건을 확인하고 “AI가 생성한 예시”로 표시하세요. 실제 급식 사진과 혼동되지 않아야 합니다.')]))
        html=html.replace('오류 문구를 복사해','오류 문구에서 주소와 개인 정보를 뺀 뒤')
    if i==3:
        html=after_heading(html,'s3',verify)
        html=html.replace('급식이 없는 날에는','등록된 자료가 없는 날에는').replace('급식이 없습니다','등록된 식단이 없습니다')
        html=after_heading(html,'s7',note('자주 나온 반찬이 인기 반찬일까?','같은 기간 원본에서 한 메뉴를 직접 세어 보세요. 횟수가 일치해도 선호도를 알려면 어떤 자료가 더 필요할까요?'))
    if i in (4,6):
        html=after_heading(html,'s2',note('연습용 자료만 사용합니다','공개한 앱의 코드는 다른 사람도 볼 수 있습니다. 이름, 학번, 연락처, 비밀 키를 넣지 마세요. 시트 편집 권한은 공개하지 않습니다. 연결을 할 수 없다면 이 차시의 <a href="#experiment">모의 시트</a>에서 규칙을 시험하세요.'))
        html=after_heading(html,'s1' if i==4 else 's5', simulator(i))
        html=html.replace('점검하기에 성공했다면 내 웹 앱 주소가 이미 들어 있습니다.', '프롬프트에는 예시 주소를 그대로 둡니다. 받은 코드에서만 내_웹앱_ID가 들어 있는 주소 전체를 연습용 웹 앱 URL로 바꾸세요.')
        html=html.replace('위에서 점검하기를 먼저 하고 프롬프트를 다시 복사합니다.', '예시 주소 전체를 내 연습용 웹 앱 URL로 바꿉니다.').replace('아래 기본 예제와 프롬프트에','아래 기본 예제에')
        html=html.replace('assets/sheetcheck.js','sheetcheck.js')
    if i==5:
        html=html.replace('4. 문제 정의','4. 화이트보드 문제 정의')
        html=after_heading(html,'s4',first)
        html=html.replace('답을 들은 그대로 한 줄씩 적습니다.', '기록해도 되는지 묻고, 알아볼 만한 정보를 빼고 뜻을 한 줄로 적습니다.')
        html=html.replace('세 명 중 두 명 이상이 겪은 일이면 그 문제로 정합니다. 아니면 다른 질문으로 다시 묻습니다.','한 사람만 겪어도 중요한 불편이 있나요? 횟수와 어려움의 크기를 함께 보고 문제를 고릅니다.')
        html=html.replace('AI가 물은 빠진 조건 하나를 시안에 적었습니다.', '종이 시안을 먼저 완성하고 AI나 짝이 물은 조건을 검토했습니다.')
    if i==6:
        html=after_heading(html,'s4',note('화이트보드에서 버튼 하나 고르기','친구가 하려는 행동과 화면에 나타날 결과를 먼저 정합니다. 배식 팀은 담는 방식이 달라질 때, 자유 팀은 데이터가 없을 때도 시험하세요.'))
    if i in (6,7):
        html=html.replace('프롬프트 아래에 지금 <code>index.html</code> 코드를 붙여 함께 보냅니다.', 'AI에는 필요한 코드만 보내세요. 보내기 전 시트 주소, 참가 코드와 개인 정보를 예시로 바꾸고 내 컴퓨터에서 다시 연결합니다.')
    if i==7:
        html=after_heading(html,'s2',note('5차시 화이트보드를 다시 펴세요','내가 예상한 수와 실제 수를 비교합니다. 두 가지 모두 선택하고 싶지 않은 사람, 화면을 잘 읽기 어려운 사람도 자기 뜻을 표현할 수 있나요?'))
        html=after_heading(html,'s5',choices('친구의 이름이 들어간 시트가 공개되어 있다면?',[
        ('단체방에 링크를 보내기','더 퍼질 수 있어요. 공유를 멈추고 선생님에게 알리세요.'),
        ('AI에 화면을 보내기','노출 범위가 커질 수 있어요. 개인정보가 있는 화면을 AI에 올리지 마세요.'),
        ('공유를 멈추고 알리기','추가 공유를 멈추고, 언제 어디에서 무슨 일이 있었는지 적어 선생님께 알립니다. 함께 권한을 확인하고 도움을 받습니다.')]))
    if i==8:
        html=html[:html.index('<h2 id="s1">')]+final+html[html.index('<h2>🎒'):]
        html=html.replace('발표할 말 준비하기','핵심 가치와 아이디어').replace('프로젝트 회고','개인 설명과 새 조건')
        html=html.replace('모둠원 누구나 발표할 말을 할 수 있습니다.', '사용자에게 줄 가치와 우리 팀의 아이디어를 설명했습니다.').replace('프로젝트 보고서로 회고를 마쳤습니다.', '각자 자신의 결정과 근거를 기록했습니다.')
    html=html.replace('<h2>🎒',journal(i,question,refs)+'<h2>🎒',1)
    html=html.replace('<ul class="checklist">',f'<ul class="checklist"><li>{check}</li>',1)
    for j in (i-1,i+1):
        if 1<=j<=8:
            html=re.sub(f'<div class="tt">{j}차시 · [^<]+</div>',f'<div class="tt">{j}차시 · {units[j-1][0]}</div>',html)
    # 기존 교재의 공개 실습을 학교 승인 범위 안에서 진행하도록 안내한다.
    if i in (4,6):
        html=html.replace('개인 @gmail.com 계정으로 다시 만듭니다.', '모의 시트를 사용하고 선생님에게 알립니다.')
        html=html.replace('개인 @gmail.com 계정으로 새 시트부터 만듭니다.', '모의 시트로 연습합니다.')
        html=html.replace('<b class="k">고급 → (안전하지 않음)으로 이동 → 허용</b>을 누릅니다. 내가 만든 스크립트라서 나오는 경고입니다.', '경고가 나오면 진행을 멈추고 선생님과 스크립트 및 요청 권한을 확인합니다.')
        html=html.replace('권한 승인 창이 나오면 4차시처럼 승인합니다.', '권한 요청은 선생님과 확인하고 허용된 범위에서만 진행합니다.')
        html=html.replace('연습용 자료만 사용합니다','학교에서 공개 실습을 허용한 경우에만 진행합니다')
        html=html.replace('의 코드를 붙여 함께 보냅니다.', '의 코드에서 웹 앱 주소를 예시로 바꾼 뒤 붙여 보냅니다.')
    if i==1:
        html=after_heading(html,'account',note('가입 조건을 확인하세요','선생님이 안내한 계정과 이용 조건을 확인합니다. 가입할 수 없다면 개인 계정을 새로 만들 필요 없이 로컬 파일로 진행하고 제출 방법을 선생님과 정합니다.'))
        html=html.replace('수업 안에 가입하지 못했으면 <b>다음 시간 전까지 숙제</b>로 합니다.', '가입하지 않는 경우에는 로컬 화면을 보여 줍니다.').replace('GitHub에 가입하고 Username을 댓글로 냈습니다. (못 했으면 숙제)', 'Username을 제출하거나 로컬 화면을 보여 주었습니다.')
    if i==2:
        html=html.replace('"assets/lesson02.js"','"lesson02.js"')
    html=html.replace('오늘은 급식이 없어','오늘 식단을 찾지 못해').replace('오늘 급식이 없으면','오늘 식단이 조회되지 않으면')
    html=html.replace('급식이 없는 날','식단이 등록되지 않은 날').replace('주말 · 방학처럼 식단이 등록되지 않은 날','식단이 등록되지 않은 날')
    html=html.replace('한 사람이 한 번','한 코드로 하루 한 번')
    write(name,html)

# Only local example code benefits from URL filling. Preserve placeholders in AI prompts.
checker=(root/'assets/sheetcheck.js').read_text()
assert "'.codewrap pre'" in checker
checker=checker.replace("'.codewrap pre'","'.codewrap.code pre'").replace('프롬프트와 코드','예제 코드')
(out/'sheetcheck.js').write_text(checker)

lesson2=(root/'assets/lesson02.js').read_text()
(out/'lesson02.js').write_text(lesson2.replace('방학이라 급식이 없어', '등록된 식단을 찾지 못해').replace('오늘은 급식이 없어','오늘 식단을 찾지 못해'))
