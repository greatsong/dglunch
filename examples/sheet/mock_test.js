// SpreadsheetApp 모의: "'"로 시작하면 글자, 숫자처럼 보이면 숫자로 바꿔 저장한다
const fs=require('fs');
function run(file){
  const sheets=[];const byName={};
  function mk(name){const rows=[];const s={name,rows,appendRow(r){rows.push(r.map(v=>typeof v==='string'&&v.startsWith("'")?v.slice(1):(typeof v==='string'&&/^\d+$/.test(v)?Number(v):v)))},getDataRange(){return{getValues:()=>rows.map(r=>r.slice())}}};byName[name]=s;sheets.push(s);return s;}
  const first=mk('시트1'); first.rows.push(['시각','날짜','메뉴','참가 코드']);
  global.SpreadsheetApp={getActiveSpreadsheet:()=>({getSheets:()=>sheets,getSheetByName:n=>byName[n]||null,insertSheet:n=>mk(n)})};
  global.ContentService={createTextOutput:t=>({t,setMimeType(){return this}}),MimeType:{JSON:1}};
  global.LockService={getScriptLock:()=>({waitLock(){},releaseLock(){}})};
  global.Utilities={formatDate:()=>'2026-12-01 09:00:00'};
  eval(fs.readFileSync(file,'utf8')+';global.doGet=doGet;global.makeCodes=typeof makeCodes==="function"?makeCodes:null;');
  return {get:p=>JSON.parse(doGet({parameter:p}).t),byName,first};
}
let m=run('sheet/Code_v1.gs');
console.log('v1 save',m.get({date:'20261201',menu:'제육볶음'}),m.get({date:'20261201',menu:'제육볶음'}),m.get({date:'20261202',menu:'딸기'}));
console.log('v1 read',m.get({date:'20261201'}),m.get({}), m.first.rows[1]);
m=run('sheet/Code_v2.gs'); makeCodes(); const c=m.byName['참가코드'].rows.map(r=>r[0]);
console.log('v2 codes',c.length,new Set(c).size,c[0]);
console.log(m.get({date:'20261201',menu:'제육볶음',code:c[0].toLowerCase()}), m.get({date:'20261201',menu:'딸기',code:c[0]}), m.get({date:'20261201',menu:'딸기',code:'AAAA'}), m.get({date:'20261202',menu:'딸기',code:c[0]}));
console.log('v2 read',m.get({date:'20261201'}));
