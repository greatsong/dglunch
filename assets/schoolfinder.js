// 메인 화면: 학교 나이스 코드 찾기. 고른 학교들을 프로젝트에 붙여 쓸 글, 코드, 표로 만들어 준다
(function () {
  const INFO = "https://open.neis.go.kr/hub/schoolInfo";
  const MEAL = "https://open.neis.go.kr/hub/mealServiceDietInfo";
  // 교육청 코드: 짧은 이름 (2026-12-24 나이스에서 확인)
  const OFFICES = {
    B10: "서울", C10: "부산", D10: "대구", E10: "인천", F10: "광주", G10: "대전", H10: "울산", I10: "세종", J10: "경기",
    K10: "강원", M10: "충북", N10: "충남", P10: "전북", Q10: "전남", R10: "경북", S10: "경남", T10: "제주", V10: "재외한국학교",
  };
  const LIMIT = 5;               // 인증키 없이 한 번에 받을 수 있는 건수
  const STORE = "dglunch-schools";
  const $ = id => document.getElementById(id);
  const form = $("sfForm"), results = $("sfResults"), status = $("sfStatus");

  for (const [code, name] of Object.entries(OFFICES)) $("sfOffice").add(new Option(name, code));

  // ---------- 나이스에 묻기 ----------
  async function ask(values) {
    const response = await fetch(INFO + "?" + new URLSearchParams({ Type: "json", ...values }));
    const data = await response.json();
    if (data.schoolInfo) return { total: data.schoolInfo[0].head[0].list_total_count, rows: data.schoolInfo[1].row };
    if (data.RESULT && data.RESULT.CODE === "INFO-200") return { total: 0, rows: [] };   // 맞는 학교가 없다
    throw new Error(data.RESULT ? data.RESULT.MESSAGE : "나이스 응답을 읽지 못했습니다.");
  }

  // 5곳이 넘으면 교육청별로, 그래도 넘으면 공립과 사립으로 나누어 다시 묻는다
  async function search(name, office, kind) {
    const base = { SCHUL_NM: name };
    if (office) base.ATPT_OFCDC_SC_CODE = office;
    if (kind) base.SCHUL_KND_SC_NM = kind;
    const first = await ask(base);
    if (first.total <= LIMIT) return first;
    const parts = office ? [first] : await Promise.all(Object.keys(OFFICES).map(code => ask({ ...base, ATPT_OFCDC_SC_CODE: code })));
    const found = new Map();
    const keep = rows => rows.forEach(row => found.set(row.ATPT_OFCDC_SC_CODE + row.SD_SCHUL_CODE, row));
    await Promise.all(parts.map(async part => {
      keep(part.rows);
      if (part.total <= LIMIT) return;
      const code = part.rows[0].ATPT_OFCDC_SC_CODE;
      const split = await Promise.all(["공립", "사립"].map(type => ask({ ...base, ATPT_OFCDC_SC_CODE: code, FOND_SC_NM: type })));
      split.forEach(half => keep(half.rows));
    }));
    return { total: first.total, rows: [...found.values()] };
  }

  // ---------- 고른 학교 ----------
  let picked = [];
  try {
    const saved = JSON.parse(localStorage.getItem(STORE));
    if (Array.isArray(saved)) picked = saved.filter(s => s && s.name && s.office && s.school);
  } catch (e) { /* 저장된 목록이 없거나 저장을 막은 브라우저 */ }
  const save = () => { try { localStorage.setItem(STORE, JSON.stringify(picked)); } catch (e) { /* 저장하지 못해도 쓸 수 있다 */ } };
  const has = s => picked.some(p => p.office === s.office && p.school === s.school);

  function el(tag, text, className) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (className) node.className = className;
    return node;
  }

  function drawResults(rows, name) {
    results.innerHTML = "";
    // 이름이 똑같은 학교, 이름이 그 말로 시작하는 학교를 먼저 보여 준다
    const rank = row => row.SCHUL_NM === name ? 0 : row.SCHUL_NM.startsWith(name) ? 1 : 2;
    rows.sort((a, b) => rank(a) - rank(b) || a.SCHUL_NM.localeCompare(b.SCHUL_NM, "ko"));
    for (const row of rows) {
      const s = { name: row.SCHUL_NM, office: row.ATPT_OFCDC_SC_CODE, school: row.SD_SCHUL_CODE, area: OFFICES[row.ATPT_OFCDC_SC_CODE] || row.LCTN_SC_NM };
      const item = el("li");
      const who = el("div", "", "who");
      who.append(el("b", s.name), el("span", [row.SCHUL_KND_SC_NM, row.ORG_RDNMA || row.LCTN_SC_NM].filter(Boolean).join(", ")));
      const codes = el("div", "", "codes");
      codes.append(el("code", s.office), el("code", s.school));
      const button = el("button");
      button.type = "button";
      const paint = () => { button.textContent = has(s) ? "담음 ✓" : "담기"; button.disabled = has(s); button.setAttribute("aria-label", s.name + (has(s) ? " 담음" : " 담기")); };
      button.onclick = () => { picked.push(s); save(); paint(); drawPicked(); };
      item.repaint = paint;
      paint();
      item.append(who, codes, button);
      results.append(item);
    }
  }

  // 코드가 맞는지 볼 수 있게 가장 최근 점심을 찾는다 (방학이면 1주씩 최대 15주 거슬러 올라간다)
  const DAY = 24 * 60 * 60 * 1000;
  const ymd = date => date.toLocaleDateString("sv-SE", { timeZone: "Asia/Seoul" }).replaceAll("-", "");
  const lunches = {};
  function lunch(s) {
    const key = s.office + s.school;
    if (!lunches[key]) lunches[key] = (async () => {
      for (let week = 0; week < 15; week++) {
        const end = new Date(Date.now() - 7 * week * DAY);
        const data = await (await fetch(MEAL + "?" + new URLSearchParams({
          Type: "json", ATPT_OFCDC_SC_CODE: s.office, SD_SCHUL_CODE: s.school, MMEAL_SC_CODE: "2",
          MLSV_FROM_YMD: ymd(new Date(end.getTime() - 6 * DAY)), MLSV_TO_YMD: ymd(end),
        }))).json();
        if (!data.mealServiceDietInfo) continue;
        const row = data.mealServiceDietInfo[1].row.at(-1);
        const menus = row.DDISH_NM.split("<br/>").map(m => m.replace(/\([0-9.\s]*\)/g, "").trim()).filter(Boolean);
        return `${Number(row.MLSV_YMD.slice(4, 6))}월 ${Number(row.MLSV_YMD.slice(6))}일: ${menus.slice(0, 4).join(", ")}`;
      }
      return "최근 점심 정보가 없습니다.";
    })().catch(() => { delete lunches[key]; return "점심을 불러오지 못했습니다."; });
    return lunches[key];
  }

  function drawPicked() {
    $("sfPicked").hidden = picked.length === 0;
    $("sfCount").textContent = picked.length;
    const body = $("sfTable");
    body.innerHTML = "";
    for (const s of picked) {
      const row = el("tr");
      const name = el("th", s.name);
      name.scope = "row";
      name.append(el("small", s.area));
      const office = el("td"), school = el("td"), meal = el("td", "불러오는 중…", "meal"), out = el("td");
      office.append(el("code", s.office));
      school.append(el("code", s.school));
      office.dataset.label = "교육청 코드"; school.dataset.label = "학교 코드"; meal.dataset.label = "최근 점심";
      lunch(s).then(text => { meal.textContent = text; });
      const remove = el("button", "빼기");
      remove.type = "button";
      remove.setAttribute("aria-label", s.name + " 빼기");
      remove.onclick = () => { picked = picked.filter(p => p !== s); save(); drawPicked(); for (const li of results.children) li.repaint(); };
      out.append(remove);
      row.append(name, office, school, meal, out);
      body.append(row);
    }
    if (picked.length) drawOutputs();
  }

  // ---------- 프로젝트에 붙일 것 ----------
  function drawOutputs() {
    const list = "const SCHOOLS = [\n" + picked.map(s =>
      `  { name: ${JSON.stringify(s.name)}, office: ${JSON.stringify(s.office)}, school: ${JSON.stringify(s.school)} },`).join("\n") + "\n];";
    const code = `// 학교 목록 (office: 교육청 코드, school: 학교 코드)
${list}

// 그 학교의 그날 점심 메뉴를 가져온다. 급식이 없는 날은 빈 목록 []
// 쓰는 법: const menus = await getMenus(SCHOOLS[0], "20261201");
async function getMenus(school, day) {
  const params = new URLSearchParams({
    Type: "json", ATPT_OFCDC_SC_CODE: school.office, SD_SCHUL_CODE: school.school,
    MMEAL_SC_CODE: "2", MLSV_YMD: day,   // 2 = 중식, 날짜는 하이픈 없는 여덟 자리
  });
  const data = await (await fetch("https://open.neis.go.kr/hub/mealServiceDietInfo?" + params)).json();
  if (!data.mealServiceDietInfo) return [];
  return data.mealServiceDietInfo[1].row[0].DDISH_NM.split("<br/>")
    .map(item => item.replace(/\\([0-9.\\s]*\\)/g, "").trim()).filter(item => item);   // 알레르기 번호를 뗀다
}`;
    const want = picked.length > 1
      ? "날짜를 고르면 아래 학교들의 그날 점심 메뉴를 나란히 비교해서 보여 주는 웹 페이지를 만들어 줘."
      : "날짜를 고르면 우리 학교의 그날 점심 메뉴를 보여 주는 웹 페이지를 만들어 줘.";
    $("sfPrompt").textContent = `${want}
- 처음에는 오늘(한국 시간) 급식이 보이게 하고, 급식이 없는 날은 안내 문구를 보여 줘.
- 아래 학교 목록과 getMenus 함수는 고치지 말고 그대로 써 줘.
- index.html 파일 하나로, 외부 라이브러리 없이 전체 코드를 한 번에 줘.

${code}`;
    $("sfCode").textContent = code;
    $("sfSheet").textContent = ["학교\t교육청 코드\t학교 코드", ...picked.map(s => [s.name, s.office, s.school].join("\t"))].join("\n");
  }

  const tabs = [...document.querySelectorAll("#sfTabs button")];
  function openTab(tab) {
    for (const t of tabs) {
      t.setAttribute("aria-selected", t === tab);
      t.tabIndex = t === tab ? 0 : -1;
      $(t.getAttribute("aria-controls")).hidden = t !== tab;
    }
  }
  tabs.forEach((tab, i) => {
    tab.onclick = () => openTab(tab);
    tab.onkeydown = e => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!step) return;
      const next = tabs[(i + step + tabs.length) % tabs.length];
      openTab(next);
      next.focus();
    };
  });

  let turn = 0;   // 늦게 온 이전 검색 결과가 새 결과를 덮지 않게 한다
  form.addEventListener("submit", async e => {
    e.preventDefault();
    const name = $("sfName").value.trim();
    if (name.length < 2) { status.textContent = "학교 이름을 두 글자 이상 적어 주세요."; return; }
    const mine = ++turn;
    status.textContent = "찾는 중…";
    results.innerHTML = "";
    try {
      const found = await search(name, $("sfOffice").value, $("sfKind").value);
      if (mine !== turn) return;
      drawResults(found.rows, name);
      status.textContent = !found.total ? "찾는 학교가 없습니다. 이름의 일부만 적거나 지역과 학교급을 ‘전체’로 바꿔 보세요."
        : found.rows.length < found.total ? `${found.total}곳 가운데 ${found.rows.length}곳을 보여 줍니다. 안 보이면 이름을 더 길게 적거나 지역을 고르세요.`
        : `${found.total}곳을 찾았습니다.`;
    } catch (error) {
      if (mine === turn) status.textContent = "나이스에 연결하지 못했습니다. 잠시 뒤 다시 찾아 주세요.";
    }
  });

  drawPicked();
})();
