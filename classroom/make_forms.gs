// 두근두근 급식실 · 차시별 수업 소감 설문 8개와 클래스룸 안내문 문서를 한 번에 만든다.
// 사용: script.new 에 이 코드를 붙여 넣고 저장 → 함수 makeAll 을 골라 실행 → 권한 승인.
// 실행이 끝나면 내 드라이브에 「두근두근 급식실 설문」 폴더가 생기고, 그 안에 설문 8개와
// 「두근두근 급식실 클래스룸 안내문」 문서(설문 링크가 채워진 안내문 8개)가 들어 있다.

const BOOK = 'https://greatsong.github.io/dglunch/';

const LESSONS = [
  { n: 1, title: '이 데이터가 있다면 우리가 어떤 문제를 해결할 수 있을까?',
    todo: ['좋아하는 메뉴에 하트 보내기', '문제 정의 한 문장 쓰기', 'GitHub·Streamlit 가입하고 세 줄짜리 첫 앱 배포하기'],
    submit: ['문제 정의 한 문장', '내 앱 주소(…streamlit.app)'] },
  { n: 2, title: '바이브 코딩으로 하트 투표 앱 만들기',
    todo: ['프롬프트 기본 포맷으로 AI에게 하트 투표 앱 주문하기', '내 앱을 하트 투표 앱으로 바꿔 배포하기', '메뉴 그림을 더해 다시 배포하기'],
    submit: ['그림이 들어간 하트 투표 앱 주소'] },
  { n: 3, title: 'API로 우리 학교 급식 불러오기',
    todo: ['나이스 급식 API 요청 주소를 브라우저로 열기', '내 앱에서 오늘 메뉴 불러오기', '날짜별 급식, 자주 나온 메뉴 화면 배포하기'],
    submit: ['자주 나온 메뉴 화면의 앱 주소'] },
  { n: 4, title: '구글 시트에 하트 저장하기',
    todo: ['구글 시트와 Apps Script 웹 앱 만들기', '웹 앱 주소를 Streamlit Secrets에 넣기', '하트가 시트에 저장되는 앱 배포하기'],
    submit: ['하트가 저장되는 앱 주소'] },
  { n: 5, title: '여러 페이지 앱과 프로젝트 시작',
    todo: ['여러 페이지 앱과 GitHub Pages 안내 페이지 만들기', '모둠·갈래·맡은 일 정하기', '팀 주제(문제 정의)와 MVP 정하기, 종이 시안 그리기'],
    submit: ['팀 주제 한 줄: 우리 팀은 (누가) (언제) (무엇을) 하도록 돕는다.', 'GitHub Pages 안내 페이지 주소'] },
  { n: 6, title: '팀 앱 만들기',
    todo: ['팀 저장소와 팀 시트 만들기', '기본 예제로 팀 앱 배포하기', '우리 팀 기능 붙이기, 참가 코드로 한 번만 제출하게 하기'],
    submit: ['팀 앱 주소(저장소 담당 한 명)'] },
  { n: 7, title: '다른 모둠과 앱 시험하고 고치기',
    todo: ['과제 카드 만들어 짝 모둠과 바꾸기', '가장 먼저 멈춘 곳 하나 기록하기', '고친 뒤 같은 입력으로 다시 실행하기'],
    submit: ['고친 팀 앱 주소(저장소 담당 한 명)'] },
  { n: 8, title: '팀 앱 시연과 제출',
    todo: ['발표 첫 문장 다듬기', '짝 모둠과 시연하기', '팀 앱 제출하기'],
    submit: ['팀 이름 / 앱 주소 / 저장소 주소 / 시연 입력 / 맡은 일(누가 무엇을)'] },
];

function makeForm_(lesson, folder) {
  const form = FormApp.create('두근두근 급식실 ' + lesson.n + '차시 수업 소감');
  form.setDescription(lesson.n + '차시 · ' + lesson.title);
  form.setEmailCollectionType(FormApp.EmailCollectionType.VERIFIED);  // 학교 계정 이메일 자동 기록
  form.addParagraphTextItem().setTitle('오늘 제일 인상적이었던 순간은?').setRequired(true);
  form.addScaleItem().setTitle('오늘 수업은 재미있었나요?').setBounds(1, 5).setLabels('전혀 재미없었다', '매우 재미있었다').setRequired(true);
  form.addParagraphTextItem().setTitle('그렇게 답한 이유는?');
  form.addScaleItem().setTitle('오늘 수업은 어려웠나요?').setBounds(1, 5).setLabels('매우 쉬웠다', '매우 어려웠다').setRequired(true);
  form.addParagraphTextItem().setTitle('어떤 부분이 어려웠나요?');
  form.addParagraphTextItem().setTitle('오늘 배운 내용으로 어떤 것을 더 만들어 보고 싶나요?');
  form.addParagraphTextItem().setTitle('마지막으로 선생님에게 하고 싶은 말');
  DriveApp.getFileById(form.getId()).moveTo(folder);
  return form.shortenFormUrl(form.getPublishedUrl());
}

function notice_(lesson, surveyUrl) {
  const page = BOOK + 'lesson0' + lesson.n + '.html';
  return [
    '[두근두근 급식실] ' + lesson.n + '차시 · ' + lesson.title,
    '',
    '오늘 할 일',
    lesson.todo.map(function (t) { return '- ' + t; }).join('\n'),
    '',
    '교재: ' + page,
    '',
    '제출(이 게시물에 댓글)',
    lesson.submit.map(function (t) { return '- ' + t; }).join('\n'),
    '',
    '수업 소감 설문(수업 끝 3분): ' + surveyUrl,
  ].join('\n');
}

function makeAll() {
  const folder = DriveApp.createFolder('두근두근 급식실 설문');
  const doc = DocumentApp.create('두근두근 급식실 클래스룸 안내문');
  const body = doc.getBody();
  LESSONS.forEach(function (lesson, i) {
    const url = makeForm_(lesson, folder);
    if (i > 0) body.appendHorizontalRule();
    notice_(lesson, url).split('\n').forEach(function (line, j) {
      const p = body.appendParagraph(line);
      if (j === 0) p.setHeading(DocumentApp.ParagraphHeading.HEADING2);
    });
    Logger.log(lesson.n + '차시 설문: ' + url);
  });
  doc.saveAndClose();
  DriveApp.getFileById(doc.getId()).moveTo(folder);
  Logger.log('안내문 문서: ' + doc.getUrl());
  Logger.log('폴더: ' + folder.getUrl());
}
