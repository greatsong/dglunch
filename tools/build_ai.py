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
guide = '<a href="whiteboard.pdf" target="_blank" rel="noopener">화이트보드 활동지 PDF ↗</a>'

# 제목 · 오늘 할 일 · 개인 기록 · 오늘의 체크 · 학생용 가이드 쪽수
units = [
 ('AI는 이번 주 급식 중 어떤 날이 제일 맛있는지 알고 있을까?', '내가 고른 하루와 AI의 예상을 나란히 놓고, 우리 반에 무엇을 물어야 할지 정합니다.', '하트 17개와 15개를 보고 처음 내린 판단은? 더 알아야 할 것은?', '내 경험과 우리 반에 대한 예상을 구분하고 첫 판단을 적었습니다.', '6~10, 17, 27~28'),
 ('말로 만드는 하트 투표 앱', '버튼의 동작을 먼저 정하고, AI와 만든 앱에 공개해도 되는 그림을 붙입니다.', '어떤 도구에 무엇을 부탁했나요? AI 제안 중 채택하거나 바꾼 부분과 이유를 쓰세요.', '내가 정한 동작을 시험하고 그림의 출처와 이용 조건을 확인했습니다.', '10~11, 16, 22~23'),
 ('나이스에서 급식표를 직접 가져오자', '메뉴 수가 다른 두 날의 하트를 비교하고, 나이스에서 실제 메뉴 수를 확인합니다.', '합계와 메뉴당 평균에서 순서가 왜 달라졌나요? 하트가 0개인 메뉴 수는 어디서 확인했나요?', '같은 날짜의 원본과 화면을 맞춰 보고 숫자가 뜻하는 바를 설명했습니다.', '7~8, 17'),
 ('하트 세 개면 세 명이 좋아한 걸까?', '집계 규칙을 바꾸고, 한 사람에게 하루를 고르게 한 결과와 비교합니다.', '처음 세던 것과 지금 세는 것은 무엇인가요? 바꾼 규칙과 결과를 적으세요. 이름이 필요했나요?', '집계 기준을 바꿔 다시 계산하고 이름 없이 모은 요일 투표 결과와 비교했습니다.', '10~11, 27~28'),
 ('화이트보드로 우리 팀 문제 정의하기', '같은 식단표에서 서로 다른 문제를 찾고, 질문과 성공 기준을 화이트보드에 그립니다.', '우리가 들은 사실과 우리 팀의 추측은 어떻게 달랐나요? 내가 제안한 기준은?', 'AI를 열기 전에 화이트보드로 문제를 설명하고 첫 예상을 남겼습니다.', '10, 16~17'),
 ('우리 팀의 아이디어를 앱으로', '첫 판서의 아이디어를 구현하고 정상 입력과 예외 입력을 비교합니다.', '참여 전후 무엇이 달라졌나요? AI가 만든 부분에 어떤 예외를 넣고 시험했나요?', '정상 입력과 예상이 빗나갈 만한 입력을 직접 시험했습니다.', '16~17, 22~23'),
 ('친구가 멈춘 곳에서 다시 생각하기', '우리 팀은 설명을 멈추고, 친구가 실제로 한 행동과 첫 예상을 비교합니다.', '원래 방법과 앱을 쓸 때 친구의 행동이 어떻게 달랐나요? 아직 확인하지 못한 점은?', '친구가 실제로 한 행동을 근거로 다음 결정을 내렸습니다.', '8~10, 29~30'),
 ('핵심 가치와 핵심 아이디어', '화이트보드로 두 가지를 먼저 설명하고, 사용자에게 변화가 생기는 장면을 시연합니다.', '내가 추가하거나 뺀 자료와 이유는? 어떤 결정이 달라졌나요? 새 조건에서도 같은 판단을 할까요?', '화이트보드 설명 뒤 시연하고, 개인별로 새 조건을 풀었습니다.', '22~23, 29, 34~35')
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
<p class="lead">같은 급식표에서 서로 다른 문제를 찾고,<br>친구의 경험을 더해 쓸모 있는 앱을 만듭니다.</p></div>
<img width="144" height="144" src="assets/img/dugeun.webp" alt=""></div>
<div class="opener"><b>“AI는 오늘 급식에서 어떤 메뉴가 가장 맛있었는지 알고 있을까?”</b>
<p>그럼 이번 주 급식 중 어떤 날이 제일 맛있는지 알고 있을까요?</p>
<a class="go" href="lesson01.html">1차시 시작하기 →</a></div>
<nav class="jump" aria-label="바로 가기"><a href="#team">모둠 프로젝트</a><a href="whiteboard.pdf">화이트보드 활동지</a><a href="guide.html">AI 사용 약속과 평가</a><a href="../index.html#school">학교 코드 찾기</a></nav>
<p class="steps">혼자 생각하기 → AI와 만들기 → 직접 검증하기 → AI를 닫고 설명하기 → 새 상황에 적용하기</p>'''
for i,(title,goal,*_) in enumerate(units,1):
    if i in (1,5):
        index+=('<h2 id="common">공통 · 내 앱 만들기</h2>' if i==1 else '<h2 id="team">모둠 프로젝트 · 학생이 참여하면 무엇이 달라질까?</h2>')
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
<h3>어떤 근거를 보여 줄까요?</h3>
<ol><li><b>문제 발견</b>　같은 표로 가능한 두 가지 질문과 한 가지를 고른 이유를 첫 판서에서 보여 줍니다.</li>
<li><b>자료와 판단</b>　어떤 정보를 왜 보탰는지, 집계 기준을 고치면 결론이 어떻게 바뀌는지 한 사례로 설명합니다.</li>
<li><b>사용자에게 생긴 변화</b>　처음 예상과 직접 관찰한 행동을 나누고, 확인하지 못한 효과는 남겨 둡니다.</li>
<li><b>나의 설명과 적용</b>　AI에 맡긴 부분과 직접 시험한 곳을 밝힙니다. 새 조건에서 내 규칙이 실패할 입력과 개선 후의 결과를 혼자 설명합니다.</li></ol>
<h2>여섯 가지 실천 목표</h2>'''
for k,n,s in [('인간 주도성',5,'친구의 말과 내 짐작을 나누고 첫 판서를 직접 합니다.'),('개인정보·데이터 관리',4,'실명과 학번이 없어도 되는지 살핍니다.'),('비판적 검증',3,'원문을 대조하고 메뉴 수에 따라 판단이 바뀌는지 봅니다.'),('정직하고 투명한 사용',6,'도구, 요청, 반영한 것과 직접 바꾼 것을 남깁니다.'),('저작권·초상권 존중',2,'그림의 출처와 이용 조건, 인물의 허락을 확인합니다.'),('다양성 존중과 안전',7,'선택에서 빠진 사람을 찾고, 노출 사고에 대처합니다.')]:
    page+=f'<a class="unit" href="lesson{n:02}.html"><span>{n}차시</span><div><b>{k}</b><small>{s}</small></div></a>'
page+=f'''<h2 id="sources">어디에서 가져왔나요?</h2>
<p>교육부·과학기술정보통신부 『학교에서의 안전한 생성형 AI 활용 가이드』</p>
<ul><li>{link(student,'중·고등학생용')} 6~11쪽 작동 원리와 실천 목표, 16~17쪽 검증, 22~23쪽 사용 표기, 27~31쪽 안전, 34~35쪽 자기점검</li>
<li>{link(teacher,'교사용')} 5쪽 가이드의 성격, 24~26쪽 사용 기준, 31~35쪽 핵심 수행과 평가 안내</li></ul>
<p class="mini-note">다섯 단계, 두 번의 화이트보드와 발표 순서는 이 프로젝트의 수업 설계입니다. 평가는 교과 성취기준과 학교 평가계획에 맞춰 안내합니다.</p>
<p><a class="go" href="lesson01.html">1차시 시작하기 →</a></p>'''
write('guide.html',page+tail)

weekly_prompt=code('나의 예상과 비교하기','이번 주 급식 중 어떤 날이 제일 맛있었을까? 우리 반 친구들이 가장 많이 골랐을 것 같은 날과 그렇게 생각한 근거를 알려 줘.\n[함께 비교할 요일과 식단만 붙이기]')
compare=f'''<h2 id="compare">AI는 이번 주 급식 중 어떤 날이 제일 맛있는지 알고 있을까?</h2>
<p>먼저 내가 실제로 먹은 날 중 가장 맛있었던 하루를 혼자 정해요. 옆 친구와 같은 메뉴를 먹었어도 답은 다를 수 있겠죠? 오늘 메뉴 하나를 고르는 질문과 한 끼 전체를 고르는 질문도 구분해 봅시다.</p>
<p><b>우리 반에서는 어떤 날을 가장 많이 고를까요?</b> 예상과 이유를 먼저 적고, AI에도 물어봅니다. 같은 주의 급식표만 보여 주세요. 이름이나 친구의 답은 넣지 않습니다. <a href="guide.html">AI 사용 약속</a></p>
{weekly_prompt}
<p>급식을 이틀 이상 함께 먹은 주를 고르세요. 아직 먹지 않은 날은 빼고, 이번 주가 짧으면 지난주로 바꿉니다. 식단은 <a href="#problem">나이스에서 확인</a>할 수 있습니다.</p>
{reveal('AI가 대답하면 어디를 살펴볼까요?', '<p>언어 모델은 배운 패턴을 바탕으로 다음에 이어질 말을 예측합니다. 식단에서 확인한 사실과 취향에 대한 추측을 나눠 보세요.</p><p>한 요일을 골랐다면 무엇을 근거로 삼았나요? 판단하기 어렵다고 했다면 무엇을 더 알아야 하나요? 조사 결과를 인용했다면 우리 반이 같은 주에 답한 자료인지 출처를 직접 엽니다. AI를 쓸 수 없으면 짝의 예상과 비교합니다.</p>')}
<h3>월요일 ♥ 17개 · 수요일 ♥ 15개</h3>
<p>두 날 모두 급식을 먹은 친구 여섯 명이 마음에 든 반찬에 하트를 남겼습니다. 연습을 위한 가상 자료입니다. 지금 보이는 숫자로 우리 팀이 내릴 첫 판단을 한 문장으로 적으세요.</p>
{choices('어떤 설명을 붙이겠어요?', [('월요일이 더 맛있었다','그렇게 생각한 까닭을 적어 두세요. 어떤 기록이 추가되면 생각을 바꿀까요?'),('월요일에 하트가 더 많았다','확인한 사실입니다. 처음 질문에 답하려면 무엇을 더 물어야 할까요?'),('아직 판단하기 어렵다','두 날을 비교하기 위해 알고 싶은 숫자나 질문을 하나 적어 보세요.')])}
<p class="ok">✓ 첫 판단과 이유는 지우지 마세요. 2~4차시에 같은 자료를 다시 살펴봅니다.</p>
'''

weekly=f'''<section class="lab" id="rules">
<h3>가상 투표 실험 · 우리 팀이 집계 방법 바꾸기</h3>
<p>두 날을 모두 먹은 여섯 명의 가상 기록입니다. A~F는 한 명당 하나씩 나눠 준 연습용 코드입니다. 같은 줄에서 A가 세 번 보이면 A가 그 메뉴에 하트를 세 번 눌렀다는 뜻입니다.</p>
<div class="board" id="rawVotes"></div>
<p>먼저 결과를 예상하세요. 한 번에 한 조건만 바꾸며 막대가 어떻게 달라지는지 봅시다.</p>
<form id="compareRules" autocomplete="off">
<fieldset class="decide"><legend>같은 코드가 같은 날 같은 메뉴에 또 누르면?</legend>
<label><input type="radio" name="counting" value="all" checked> 누를 때마다 세기</label>
<label><input type="radio" name="counting" value="once"> 첫 번째만 세기</label></fieldset>
<fieldset class="decide"><legend>두 날의 메뉴 수가 다르다면?</legend>
<label><input type="radio" name="unit" value="total" checked> 하루 합계</label>
<label><input type="radio" name="unit" value="average"> 메뉴 한 가지당 평균</label></fieldset>
</form>
<div class="bars" id="ruleBars"></div><p role="status"></p>
<p>가장 맛있었던 하루를 물은 적이 있나요? 방금 계산한 값이 무엇을 말해 주는지 짝에게 설명하세요.</p>
</section>
<p>세는 기준을 바꾼 뒤에도 한 가지가 남았습니다. <b>“실제로 먹은 날 중 가장 맛있었던 하루는 언제였나요?”</b> 가상 자료에서는 같은 여섯 명이 다시 답합니다. 우리 반에서는 참여를 원하는 친구에게 한 번씩 묻습니다.</p>
<h3>우리 반에 물어보려면 이름이 필요할까요?</h3>
{choices('가장 많이 선택한 날을 세려면 어떤 정보가 필요할까요?', [('이름과 요일','한 표씩만 받고 싶다면 이름 없이 한 장씩 나눠 주고 섞어 볼까요? 누가 어떤 날을 골랐는지 남길 이유를 생각하세요.'),('선택한 요일만','요일별 표 수를 세는 데 충분합니다. 다만 요일마다 식사한 인원은 알 수 없어요.'),('식습관과 건강 정보','지금 질문에는 필요하지 않습니다. 건강 정보나 자유 서술 없이도 답할 수 있는 방법을 찾으세요.')])}
<section class="lab" id="weekly">
<h3>한 사람 한 장 · 우리 반의 선택</h3>
<p>이름 없이 종이에 요일 하나만 씁니다. 비교하기 어렵거나 고르고 싶지 않으면 ‘보류’를 택하거나 참여하지 않아도 됩니다. 섞어서 센 뒤 진행자 한 명이 요일별 <b>합계만</b> 입력합니다.</p>
<p class="mini-note">참여자가 두 날을 함께 먹지 않았다면 어느 날들이 비교 대상이었는지 결과에 덧붙이세요. 급식이 없거나 비교하지 않은 날은 빈칸, 후보였으나 선택을 받지 못한 날은 0으로 적으세요. 이 화면은 다른 기기와 연결되지 않습니다.</p>
<form id="weekForm" autocomplete="off">
<div class="counts">{''.join(f'<label>{k}<input type="number" step="1" min="0" max="9999" inputmode="numeric" data-label="{k}"></label>' for k in ('월','화','수','목','금','보류'))}</div>
<button type="submit">결과 보기</button> <button type="button" id="sample">가상 자료로 연습</button> <button type="reset" class="clear">비우기</button>
</form>
<div id="chart" class="bars"></div><p role="status">응답 합계는 전송하거나 저장하지 않습니다.</p>
</section>
{reveal('우리 반 결과를 어디까지 말할 수 있을까요?', '<p>“이번 조사에서 요일을 고른 ○명 중 ○명이 ○요일을 골랐다.” 동점이면 함께 말하고, 보류는 따로 셉니다. 급식을 먹은 사람이 날마다 다르면 어떤 날의 만족도가 더 높은지 이 결과만으로 알 수 없습니다.</p><p>예상이 맞았더라도 실제 응답을 받기 전에 할 수 없었던 말은 무엇인가요? 답이 다르면 어떤 경험이 빠졌을까요? 개인별 응답은 AI에 보내지 않고 집계가 끝난 종이는 수업 약속에 따라 정리합니다.</p>')}
'''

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

discover = '''<section id="discover" class="lab">
<h3>급식표 하나로 누구의 어떤 문제를 풀 수 있을까요?</h3>
<p>가상의 한 주입니다. 수업에서 쓰는 식단표의 날짜와 반찬 이름 두 칸만 가져왔다고 생각하세요.</p>
<table class="daymap"><thead><tr><th>급식일</th><th>반찬 예시</th></tr></thead><tbody>
<tr><td>월</td><td>버섯잡채 · 두부구이</td></tr><tr><td>수</td><td>제육볶음 · 버섯잡채</td></tr><tr><td>금</td><td>두부구이 · 시금치나물</td></tr></tbody></table>
<p>이 표만으로 바로 도울 수 있는 일 하나를 해 보세요. 버섯잡채가 언제 나왔나요? 가장 자주 나온 반찬이 하나뿐인가요?</p>
<p><b>먼저 팀의 질문 두 개를 씁니다.</b> 다른 사람의 입장에서도 같은 표를 읽어 보세요. 그 뒤 아래에서 하나씩 열고, 학생들에게 딱 한 가지를 더 물을 수 있다면 무엇을 물을지 정합니다.</p>'''
paths=[
 ('반찬이 기억나지 않는 친구','“수요일에 제육볶음 옆에 있던 게 뭐였지?” 날짜와 함께 나온 메뉴를 대조하면 버섯잡채를 찾을 수 있어요.',
  '처음에는 날짜만 고르게 했어요. 친구가 “요일은 모르지만 제육볶음은 기억나”라고 합니다.',
  '같이 나온 음식으로 찾는 기능을 만듭니다. 날짜만 고를 때와 비교해 친구가 도움 없이 정확한 이름을 찾는지 봅니다.'),
 ('급식 소개 글을 쓰는 방송부','버섯잡채와 두부구이가 두 번씩 나왔어요. 자주 나오는 두 메뉴 중 무엇을 먼저 소개할까요?',
  '가상으로 여섯 명에게 두 메뉴 중 설명이 더 필요한 쪽을 물었어요. 버섯잡채 4명, 두부구이 1명, 둘 다 필요 없음 1명입니다.',
  '버섯잡채 설명부터 시험합니다. 설명을 읽은 뒤 친구가 어떤 음식인지 자기 말로 설명하는지 확인합니다.'),
 ('다음 달 급식 의견을 낼 학생회','한 번 나온 반찬 두 가지를 찾습니다. 둘 중 하나를 다시 제안하려면 어떤 자료가 더 필요할까요?',
  '두 반찬을 모두 먹은 여섯 명의 가상 응답입니다. 다시 먹고 싶은 쪽은 시금치나물 3명, 제육볶음 2명, 둘 다 아님 1명입니다.',
  '두 후보의 응답을 함께 보여 줍니다. 대표가 전교생의 취향으로 확대하지 않고 이 여섯 명의 의견과 추가로 들어야 할 목소리를 말할 수 있나요?')]
for person,known,extra,decision in paths:
    discover+=reveal(person,f'<p>{known}</p>'+reveal('물어볼 내용을 정했어요 · 추가 자료 열기',f'<p>{extra}</p><p><b>이제 무엇을 다르게 하겠어요?</b></p>'+reveal('팀의 결정과 비교하기',decision)))
discover+='''<p class="ok">✓ 위 예시는 연습입니다. 이제 우리 학교의 실제 식단표에서 새 질문을 찾으세요. “이 자료가 더 있어도 우리가 하는 일이 그대로라면, 꼭 모아야 할까?”</p></section>'''

value = {
 1: ('problem','이 자료가 있어서 새로 할 수 있는 일','급식일과 메뉴 이름만 가지고 친구가 잊어버린 반찬을 찾아주세요. 어느 날 어떤 반찬과 같이 나왔는지 묻습니다. 이제 같은 표로 학생회가 할 수 있는 일도 한 가지 생각하세요.'),
 2: ('s4','누가 쓰느냐에 따라 첫 버튼이 달라져요','같은 메뉴 목록에서 어제 먹은 음식을 찾는 친구와 다음 달 의견을 받는 학생회가 처음 누를 버튼을 각각 그리세요. 한 쪽을 골라 구현하고 그 이유를 적어 둡니다.'),
 3: ('s3','원문으로 해결할 질문과 더 물어야 할 질문','식단표에서 두 날짜를 골라 같은 반찬을 찾아보세요. 등장 횟수로 답할 수 있는 질문과 먹어 본 학생에게 물어야 답할 수 있는 질문을 짝과 하나씩 바꿔 냅니다.'),
 4: ('s2','이번에 더한 자료는 어떤 결정을 바꿨나요?','요일별로 직접 받은 응답과 메뉴의 하트 수를 구분하세요. 조사한 자료가 없었을 때와 지금, 할 수 있는 말을 각각 씁니다. 가상 조사와 실제 조사도 구분합니다.'),
 5: ('s4','첫 판서에 화살표 하나를 더하세요','지금 있는 자료 → 학생이 참여해 보탤 정보 한 가지 → 달라지는 결정. 왜 그 정보가 필요한가요? 같은 목적을 더 적은 정보로 이룰 수 있으면 수집 내용을 줄입니다.'),
 6: ('s4','학생이 참여하기 전과 후를 한 번씩 실행하세요','자료가 없을 때 무엇을 보여 줄까요? 가상 응답 한 건을 넣은 뒤 안내나 추천이 어떻게 달라져야 할까요? 둘을 예상하고 시험합니다. AI가 실제 응답을 대신 채우지 않게 하세요.'),
 7: ('s2','앱이 작동했다면, 친구에게도 도움이 됐나요?','같은 목적의 과제를 원래 식단표와 새 앱에서 각각 해 보게 하세요. 두 모둠은 순서를 바꿉니다. 도움 없이 해낸 수, 걸린 시간, 잘못 고른 횟수 중 하나를 먼저 정하고 비교합니다. 차이가 없어도 그대로 남깁니다.'),
 8: ('s2','학생이 참여해서 달라진 한 장면','먼저 원래 자료만 있을 때, 이어서 친구가 보탠 정보가 있을 때를 보여 주세요. 기능이 달라진 곳과 친구가 실제로 더 잘하게 된 일을 나누어 말합니다. 아직 확인하지 못한 효과는 다음 시험으로 남깁니다.')
}

first=f'''<p><b>필수 · 기기와 AI를 닫습니다.</b> 모둠원이 돌아가며 화이트보드에 씁니다. 학생을 알아볼 수 있는 말은 빼고 모둠에서 실제 들은 내용만 사용합니다. {guide}</p>'''
first+=board([('① 사람과 상황','누가 언제 곤란했나요? 한 컷으로 그리세요.'),('② 문제','사용자가 하려던 일은? 들은 말과 우리 짐작을 구분하세요.'),('③ 바라는 변화','무엇이 쉬워져야 할까요? 도울 방법 한 가지를 그리세요.'),('④ 성공 기준','친구 몇 명 중 몇 명이 설명 없이 어떤 행동을 할까요?')])
first+=note('짝이 우리 문제를 한 문장으로 다시 말하면','다르게 이해한 부분은 고치고, 첫 판서와 예상을 모둠 기록으로 남깁니다. 7차시에 같은 기준으로 비교합니다. 종이 시안까지 완성한 뒤 AI를 엽니다.')

final=f'''<h2 id="s1">1. 화이트보드로 먼저 설명하기</h2>
<p><b>필수 · AI와 앱 화면을 닫습니다.</b> 5차시 판서와 7차시 기록을 살펴보고 화이트보드를 둘로 나눕니다. 각 칸에 한 문장이나 그림을 남긴 뒤, 자기 말로 설명하세요. {guide}</p>'''
final+=board([('핵심 가치','누구에게 어떤 변화를 주고 싶었나요?<br>“우리 팀은 ___가 이제 ___할 수 있길 바랍니다.”'),('핵심 아이디어','어떤 발상으로 그 변화를 만드나요?<br>“그래서 우리는 ___하는 방법을 생각했습니다.”')])
final+='<p>어떤 관찰이 그 생각을 뒷받침하나요? “친구가 ___해 줘서 처음으로 ___을 알게 됐어요.” 실제 관찰을 근거로 우리 팀이 바꾼 점 또는 유지한 이유를 말하세요.</p>'
final+=reveal('식단 팀의 화이트보드 · 가상 발표 예시','''<p><b>핵심 가치</b>　반찬 이름이 떠오르지 않아도 자기 취향을 표현할 수 있으면 좋겠어요.</p>
<p><b>핵심 아이디어</b>　두 가지씩 보여 주고 더 먹고 싶은 반찬을 고르게 했어요. 한 친구가 둘 다 싫다고 해서 ‘둘 다 안 고르기’도 넣었어요.</p>
<p>이 예시는 가상입니다. 여러분의 발표에는 직접 보고 들은 사실만 쓰세요.</p>''')
final+='''<h2 id="s2">2. 그 가치를 보여 주는 한 장면 시연하기</h2>
<ol><li>판서 설명을 마친 뒤 앱을 엽니다. 사용자에게 변화가 생기는 장면을 하나 고릅니다.</li>
<li>친구에게 직접 해 보게 합니다. 예컨대 두 반찬 모두 싫을 때 건너뛰고 표가 늘지 않았는지 확인합니다.</li>
<li>짝 모둠이 답합니다. “어느 장면이 도움이 되었나요? 아직 어려운 점은요?” 역할을 바꿉니다.</li></ol>
<p class="ok">✓ 판서 설명 2분 → 시연 1분 → 짝의 피드백 1분</p>
<h2 id="s3">3. 팀 기록 제출하기</h2>'''
final+=code('클래스룸 과제에 제출','팀 이름 / 앱 주소 / 저장소 주소\n핵심 가치와 핵심 아이디어\n시연한 상황과 결과\n학생 참여 전후 달라진 결정과 근거, 아직 확인하지 못한 점')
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

# 같은 여섯 명, 같은 가상 투표. 관찰 → 집계 규칙 → 재조사 순서로 공개한다.
follow = {
 2: ('첫 판단 다시 보기 · 버튼 수를 바꾸면?',
     '<p>1차시의 17개와 15개를 떠올리세요. 월요일 화면에는 메뉴 버튼이 5개, 수요일에는 3개였습니다. 종이에 두 화면을 그려 모든 버튼을 한 번씩 눌렀을 때의 합계를 비교하세요.</p>'
     '<p>두 날을 똑같이 좋아해도 하트 수가 달라질 수 있나요? 앱을 고치기 전에 공정하게 비교할 방법을 한 가지씩 제안하세요.</p>'),
 3: ('첫 판단 다시 보기 · 무엇으로 나눌까요?',
     '<p>가상 기록을 메뉴별로 나눠 봤어요. 월요일은 5, 4, 3, 3, 2개였고 수요일은 6, 5, 4개였습니다. 수업에서 받은 나이스 원문과 달리 이 숫자는 친구들이 누른 횟수입니다.</p>'
     '<p>메뉴 한 가지당 하트 수를 구하면 순서가 어떻게 될까요? 하트를 못 받은 메뉴를 계산에서 빼도 될까요?</p>'
     +reveal('계산한 뒤 비교하기','월요일은 17 ÷ 5 = 3.4개, 수요일은 15 ÷ 3 = 5개입니다. 하트 0개인 메뉴도 제공됐다면 포함합니다. 메뉴당 반응이 많다는 말과 한 끼를 더 좋아한다는 말은 같을까요?')),
 4: ('첫 판단 다시 보기 · 같은 버튼을 여러 번 눌렀다면?',
     '<p>가상의 첫 앱에서는 같은 메뉴를 여러 번 눌러도 하트가 늘었습니다. 한 친구가 월요일에 같은 메뉴를 세 번 누르면 몇 건으로 셀까요? 어떤 질문이라면 세 건 모두 의미가 있을까요?</p>'
     +'<p>먼저 아래 모의 시트에서 A와 B로 같은 메뉴를 눌러 보세요. 같은 메뉴 두 줄이 보인다고 하나를 지워도 될까요? <a href="#rules">가상 기록으로 직접 기준 바꾸기</a></p>'),
 6: ('첫 판단 다시 보기 · 하루 한 번과 한 주 한 번',
     '<p>기본 예제는 같은 코드로 급식일마다 한 번씩 제출할 수 있어요. “한 주 중 하루 고르기”를 한다면 월요일과 수요일에 같은 코드로 각각 표를 낼 수 있어도 될까요?</p>'
     +reveal('모둠 규칙을 쓴 뒤 비교하기','요일 투표라면 조사 주간과 참가 코드가 같을 때 중복으로 보고, 고른 요일은 결과로 보관할 수 있어요. 반찬별 반응을 모을 때는 기준이 달라집니다. 기본 예제의 규칙을 그대로 쓸지 고칠지 정하고, 틀릴 만한 입력을 시험하세요.')),
 7: ('첫 판단 다시 보기 · 빠진 사람은?',
     '<p>수요일에 결석한 친구도 월요일을 골랐습니다. 의견을 지우지 않고 이 결과를 어떻게 설명할까요? 보류와 무응답을 구분하고, 두 날을 모두 먹은 사람만 대상으로 할 때 놓치는 경험도 이야기하세요.</p>'),
 8: ('나의 첫 문장을 다시 읽기',
     '<p>첫날 17개와 15개를 보고 쓴 말을 펼치세요. “무엇을 세었는지 확인하고 나니 ___까지 말할 수 있다.” 이제 자기 팀의 자료로도 한 문장을 씁니다. 새 조건은 선생님이 현장에서 알려 줍니다.</p>')
}

for i,(title,goal,question,check,refs) in enumerate(units,1):
    name=f'lesson{i:02}.html'
    html=(root/name).read_text()
    html=re.sub(r'<title>.*?</title>',f'<title>{i}차시 · {title} · 두근두근 급식실</title>',html,count=1)
    html=re.sub(r'<h1>.*?</h1>',f'<h1>{title}</h1>',html,count=1)
    html=re.sub(r'<div class="make-banner">.*?</ul>\s*</div>',f'<div class="make-banner"><div class="t">🎯 오늘 하는 것</div>{goal}</div>',html,count=1,flags=re.S)
    html=html.replace('</nav>', '<a href="#record">내 기록</a></nav>',1)
    if i==1:
        html=html.replace('<a href="#vote">','<a href="#compare">나와 AI의 예상</a><a href="#vote">',1).replace('</nav>','</nav>'+compare,1)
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
        html=after_heading(html,'s3',note('학생의 참여가 꼭 필요한 문제를 찾아요','학생이 한 명도 참여하지 않아도 똑같은 답을 낼 수 있나요? 그렇다면 누구의 어떤 경험을 더 알아야 실제 결정을 도울 수 있을지 질문을 바꾸세요.'))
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
        html=html.replace('<h1>'+title+'</h1>','<h1>AI는 오늘 급식에서 어떤 메뉴가 가장 맛있었는지 알고 있을까?</h1>')
        html=after_heading(html,'vote',note('버튼을 누르는 순간 무엇을 세게 될까요?', '아래는 실제 메뉴에 반응하는 화면입니다. 연습용 가상 자료와 구별하세요. 입력 전, 이름과 학번을 알아야 하는지와 어떤 정보가 남는지 이야기합니다.'))
        html=html.replace('이 데이터가 있다면<br>우리가 어떤 문제를 해결할 수 있을까?', '학생들이 직접 참여해야만<br>알 수 있는 것은 무엇일까요?')
        html=html.replace('하트 데이터와 급식 데이터를 떠올리며, 급식 데이터에 대한 내 질문 한 문장을', '누가 어떤 결정을 내릴 때 학생들의 경험이 필요할지 생각하고, 내 질문 한 문장을')
        html=html.replace('이번 주 당곡고 점심 메뉴와 칼로리를 데이터에서 찾았습니다.', '원문에서 확인할 수 있는 항목과 실제로 먹은 사람에게 물어봐야 할 항목을 나눴습니다.')
        html=html.replace('당곡고 이번 주 급식 데이터 ↗</a>를 엽니다.', '당곡고 이번 주 급식 데이터 ↗</a>를 엽니다. 날짜 범위의 숫자를 바꾸면 다른 주도 조회할 수 있어요. <a href="#compare">질문으로 돌아가기</a>')
        html=after_heading(html,'account',note('가입 조건을 확인하세요','선생님이 안내한 계정과 이용 조건을 확인합니다. 가입할 수 없다면 개인 계정을 새로 만들 필요 없이 로컬 파일로 진행하고 제출 방법을 선생님과 정합니다.'))
        html=html.replace('수업 안에 가입하지 못했으면 <b>다음 시간 전까지 숙제</b>로 합니다.', '가입하지 않는 경우에는 로컬 화면을 보여 줍니다.').replace('GitHub에 가입하고 Username을 댓글로 냈습니다. (못 했으면 숙제)', 'Username을 제출하거나 로컬 화면을 보여 주었습니다.')
    if i==2:
        html=html.replace('"assets/lesson02.js"','"lesson02.js"')
    html=html.replace('오늘은 급식이 없어','오늘 식단을 찾지 못해').replace('오늘 급식이 없으면','오늘 식단이 조회되지 않으면')
    html=html.replace('급식이 없는 날','식단이 등록되지 않은 날').replace('주말 · 방학처럼 식단이 등록되지 않은 날','식단이 등록되지 않은 날')
    html=html.replace('한 사람이 한 번','한 코드로 하루 한 번')
    if i in follow:
        label,fragment=follow[i]
        target={2:'s4',3:'s7',4:'s1',6:'s5',7:'s3',8:'s4'}[i]
        html=after_heading(html,target,f'<div id="data-step">{note(label,fragment)}</div>')
        html=html.replace('<a href="#record">','<a href="#data-step">첫 판단 다시 보기</a><a href="#record">',1)
    if i==4:
        html=html.replace('<h2 id="s2">',weekly+'<h2 id="s2">',1)
        html=html.replace('<a href="#record">','<a href="#rules">집계 실험</a><a href="#weekly">요일 투표</a><a href="#record">',1)
    key,heading,task=value[i]
    html=after_heading(html,key,note(heading,task))
    if i==5:
        html=after_heading(html,'s2',discover)
        html=html.replace('<a href="#s2">2. 모둠과 갈래 정하기</a>', '<a href="#s2">2. 한 식단표, 세 가지 문제</a>').replace('2. 모둠과 갈래 정하기','2. 한 식단표, 세 가지 문제')
    write(name,html)

# Only local example code benefits from URL filling. Preserve placeholders in AI prompts.
checker=(root/'assets/sheetcheck.js').read_text()
assert "'.codewrap pre'" in checker
checker=checker.replace("'.codewrap pre'","'.codewrap.code pre'").replace('프롬프트와 코드','예제 코드')
(out/'sheetcheck.js').write_text(checker)

lesson2=(root/'assets/lesson02.js').read_text()
(out/'lesson02.js').write_text(lesson2.replace('방학이라 급식이 없어', '등록된 식단을 찾지 못해').replace('오늘은 급식이 없어','오늘 식단을 찾지 못해'))
