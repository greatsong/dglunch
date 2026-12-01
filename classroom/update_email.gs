// 「두근두근 급식실 설문」 폴더의 설문 8개를 학교 계정 이메일 자동 기록으로 바꾸고 설명 문구를 정리한다.
function updateEmail() {
  const folders = DriveApp.getFoldersByName('두근두근 급식실 설문');
  const folder = folders.next();
  const files = folder.getFilesByType(MimeType.GOOGLE_FORMS);
  let n = 0;
  while (files.hasNext()) {
    const form = FormApp.openById(files.next().getId());
    form.setEmailCollectionType(FormApp.EmailCollectionType.VERIFIED);
    form.setDescription(form.getDescription().split('\n')[0]);
    Logger.log(form.getTitle() + ' → 이메일 자동 기록');
    n++;
  }
  Logger.log('바꾼 설문 ' + n + '개');
}
