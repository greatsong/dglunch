// SpreadsheetApp 등을 흉내 내어 Code.gs 논리를 확인한다(시트는 숫자처럼 보이는 문자열을 숫자로 바꾼다)
const fs=require('fs');
const sheets={};
function mkSheet(name){const rows=[];return {rows,appendRow(r){rows.push(r.map(v=>typeof v==='string'&&/^\d+$/.test(v)?Number(v):v))},getDataRange(){return {getValues:()=>rows.map(r=>r.slice())}}};}
global.SpreadsheetApp={getActiveSpreadsheet:()=>({getSheetByName:n=>sheets[n]||null,insertSheet:n=>(sheets[n]=mkSheet(n))})};
global.ContentService={createTextOutput:t=>({t,setMimeType(){return this}}),MimeType:{JSON:1}};
global.LockService={getScriptLock:()=>({waitLock(){},releaseLock(){}})};
eval(fs.readFileSync('Code.gs','utf8'));
makeCodes();
const codes=sheets['참가코드'].rows.slice(1).map(r=>r[0]);
console.log('codes',codes.length,codes.slice(0,5), new Set(codes).size);
const post=b=>JSON.parse(doPost({postData:{contents:JSON.stringify(b)}}).t);
const get=d=>JSON.parse(doGet({parameter:d?{date:d}:{}}).t);
console.log(post({date:'20261201',menu:'제육볶음',code:codes[0].toLowerCase()}));
console.log(post({date:'20261201',menu:'배추김치',code:codes[0]}));
console.log(post({date:'20261201',menu:'배추김치',code:'ZZZZ1'}));
console.log(post({date:'20261202',menu:'딸기',code:codes[0]}));
console.log(post({date:'20261201',menu:'배추김치',code:codes[1]}));
console.log(get('20261201'), get());
