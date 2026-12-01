// FormApp·DocumentApp·DriveApp 모의로 make_forms.gs 를 실행하고 안내문.md 를 만든다(설문 링크 자리는 표시만)
const fs = require('fs');
const calls = [];
const chain = (name) => new Proxy(function () {}, { get: (t, k) => (...a) => { calls.push(name + '.' + String(k) + '(' + a.map(x => JSON.stringify(x)).join(',') + ')'); return chain(name); } });
let formNo = 0;
global.FormApp = { create: (t) => { formNo++; calls.push('FormApp.create(' + t + ')'); const f = chain('form' + formNo); return new Proxy({}, { get: (o, k) => k === 'getId' ? () => 'id' + formNo : k === 'getPublishedUrl' ? () => 'https://docs.google.com/forms/d/e/x' + formNo + '/viewform' : k === 'shortenFormUrl' ? (u) => 'https://forms.gle/설문' + formNo : (...a) => { calls.push('form.' + String(k) + '(' + a.map(x => JSON.stringify(x)).join(',') + ')'); return f; } }); } };
const paras = [];
global.DocumentApp = { ParagraphHeading: { HEADING2: 'H2' }, create: () => ({ getBody: () => ({ appendHorizontalRule: () => paras.push('---'), appendParagraph: (l) => { paras.push(l); return { setHeading: (h) => { paras[paras.length - 1] = '## ' + l; } }; } }), saveAndClose() {}, getId: () => 'doc', getUrl: () => 'https://docs.google.com/document/d/doc' }) };
global.DriveApp = { createFolder: () => ({ getUrl: () => 'https://drive.google.com/folder' }), getFileById: () => ({ moveTo() {} }) };
global.Logger = { log: (m) => console.log(m) };
eval(fs.readFileSync('make_forms.gs', 'utf8') + ';makeAll();');
console.log('forms', formNo, 'scale items', calls.filter(c => c.includes('addScaleItem')).length, 'paragraph items', calls.filter(c => c.includes('addParagraphTextItem')).length);
const md = '# 두근두근 급식실 · 차시별 구글 클래스룸 안내문\n\n설문 링크는 `make_forms.gs`를 실행하면 채워집니다. 아래는 링크 자리만 표시한 미리보기입니다.\n\n' + paras.join('\n').replace(/https:\/\/forms\.gle\/설문(\d)/g, '(make_forms.gs 실행 후 $1차시 설문 링크)') + '\n';
fs.writeFileSync('안내문.md', md);
