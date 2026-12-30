'use strict';
document.querySelectorAll('.decide').forEach(group => {
  group.addEventListener('click', e => {
    const choice = e.target.closest('button[data-why]');
    if (!choice) return;
    group.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === choice)));
    group.querySelector('output').textContent = choice.dataset.why;
  });
});

const day = document.querySelector('#day');
if (day) {
  const read = document.querySelector('#readMeal');
  const source = document.querySelector('#source');
  const meal = document.querySelector('#meal');
  const url = () => 'https://open.neis.go.kr/hub/mealServiceDietInfo?' + new URLSearchParams({
    Type:'json', ATPT_OFCDC_SC_CODE:'B10', SD_SCHUL_CODE:'7010073',
    MMEAL_SC_CODE:'2', MLSV_YMD:day.value.replaceAll('-', '')
  });
  day.addEventListener('input', () => {
    if (day.validity.valid) source.href = url();
    else source.removeAttribute('href');
    meal.textContent = '날짜를 확인한 뒤 다시 조회하세요.';
  });
  read.addEventListener('click', async () => {
    if (!day.reportValidity()) return;
    source.href = url();
    read.disabled = day.disabled = true;
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 10000);
    meal.textContent = '나이스에서 조회 중…';
    try {
      const response = await fetch(url(), {signal: controller.signal});
      if (!response.ok) throw Error();
      const json = await response.json();
      if (json.RESULT?.CODE === 'INFO-200') {
        meal.textContent = day.value + ' · 등록된 식단이 없습니다. 급식 운영 여부는 학교 안내를 확인하세요.';
        return;
      }
      const row = json.mealServiceDietInfo?.[1]?.row?.[0];
      if (row?.SD_SCHUL_CODE !== '7010073' || row.MLSV_YMD !== day.value.replaceAll('-', '') ||
          row.MMEAL_SC_CODE !== '2' || !row.DDISH_NM) throw Error();
      meal.textContent = [day.value, row.SCHUL_NM, row.MMEAL_SC_NM, row.CAL_INFO,
        row.DDISH_NM.replace(/<br\s*\/?>/gi, ' · ')].join(' / ');
    } catch {
      meal.textContent = '조회에 실패했습니다. 다시 시도하거나 원문을 여세요. 아래 실험 기록도 이용할 수 있습니다.';
    } finally {
      clearTimeout(timeout);
      read.disabled = day.disabled = false;
    }
  });
}

const sheet = document.querySelector('[data-rule]');
if (sheet) {
  const coded = sheet.dataset.rule === '6';
  const used = new Set();
  const list = sheet.querySelector('ol');
  const status = sheet.querySelector('[role=status]');
  sheet.querySelectorAll('[data-vote]').forEach(button => {
    button.addEventListener('click', () => {
      const code = button.dataset.vote;
      if (coded && used.has(code)) {
        status.textContent = code + '는 이미 투표했습니다. 기존 선택을 유지합니다. 총 ' + list.childElementCount + '줄';
        return;
      }
      used.add(code);
      const row = document.createElement('li');
      row.textContent = coded ? button.textContent : button.textContent.split(' · ')[1];
      list.append(row);
      status.textContent = '저장했습니다. 총 ' + list.childElementCount + '줄';
    });
  });
  sheet.querySelector('.clear').addEventListener('click', () => {
    used.clear();
    list.replaceChildren();
    status.textContent = '시트가 비어 있습니다.';
  });
}

const record = document.querySelector('#record');
if (record) {
  document.querySelector('#saveNote').addEventListener('click', () => {
    const fields = [...record.querySelectorAll('textarea')];
    const status = record.querySelector('[role=status]');
    if (fields.every(f => !f.value.trim())) {
      status.textContent = '내가 한 일을 먼저 적어 보세요.';
      fields[0].focus();
      return;
    }
    const title = record.dataset.unit + '차시 · ' + document.querySelector('h1').innerText;
    const notes = fields.map(f => f.parentElement.firstChild.textContent + '\n' + f.value.trim());
    const file = new Blob(['\uFEFF', [title, ...notes].join('\n\n')], {type:'text/plain;charset=utf-8'});
    const a = document.createElement('a');
    a.href = URL.createObjectURL(file);
    a.download = '급식실_' + record.dataset.unit + '차시_개인기록.txt';
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 5000);
    status.textContent = '내려받은 파일을 확인하세요.';
  });
}
