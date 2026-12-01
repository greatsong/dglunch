// 8차시 프로젝트 회고: 「2026 2학기 VPython 프로젝트 보고서」 구성을 따른 급식 웹앱 프로젝트 보고서 설문을 만든다.
function makeReport() {
  const form = FormApp.create('2026 2학기 급식 웹앱 프로젝트 보고서');
  form.setDescription('두근두근 급식실 8차시 · 프로젝트 회고');
  form.setEmailCollectionType(FormApp.EmailCollectionType.VERIFIED);
  const q = (t) => form.addParagraphTextItem().setTitle(t).setRequired(true);
  form.addTextItem().setTitle('학번을 알려주세요!').setRequired(true);
  form.addTextItem().setTitle('이름을 알려주세요!').setRequired(true);
  q('팀원의 학번, 이름을 알려주세요.');
  q('우리 팀이 만든 프로젝트 이름은?(생기부에 들어갈 내용이니 상의하여 잘 작성하세요!)');
  q('이 주제를 선택하게 된 계기는?');
  form.addTextItem().setTitle('프로젝트의 깃허브 링크를 올려주세요.').setRequired(true);
  form.addTextItem().setTitle('프로젝트의 스트림릿 웹앱 링크를 올려주세요.').setRequired(true);
  q('여러분은 팀에서 어떤 역할을 담당하였나요?');
  q('프로젝트에서 가장 어려웠던 순간은?');
  q('그 어려움을 어떻게 해결하였나요?');
  q('이 프로젝트를 더 발전시킨다면 어떻게 발전시키고 싶나요?');
  q('프로젝트 과정에서 내가 배우고 느낀 점을 작성해주세요.(문제 정의, MVP 만들기, 다른 모둠과 시험하고 고친 과정, 협력 과정 등 프로젝트 전체적으로)');
  q('마지막으로, 선생님께 하고 싶은 말!');
  const folder = DriveApp.getFoldersByName('두근두근 급식실 설문').next();
  DriveApp.getFileById(form.getId()).moveTo(folder);
  Logger.log('보고서: ' + form.shortenFormUrl(form.getPublishedUrl()));
}
