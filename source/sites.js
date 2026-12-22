/* 검색 결과로 나오는 사이트들. 사이트마다 다른 껍데기(skin)를 쓴다.
   본문 표기: [[id]] = 고정할 수 있는 줄, {{글}} = 검색 단어가 표시되는 글, %이름% = 그림 */
const SITES = {
  gb: { skin: 'old', name: '한빛사진관', since: 'since 1979', count: '0 0 4 8 2 1', tabs: [
    ['대문', `<h3>어서 오세요, 한빛사진관입니다.</h3><p>1979년부터 월천 주민의 얼굴을 찍어 왔습니다. 돌사진, 증명사진, 가족사진, 출장 촬영까지 정성껏 모십니다.</p><p class="pic"><img src="%print0%" alt=""><small>이달의 사진. 구민회관 경로잔치</small></p><p class="new"><b>새 소식</b> 방명록이 생겼습니다. 많이 놀러 오세요.</p>`],
    ['소개', `<h3>사진관 소개</h3><p>{{<b>사장 오병락</b>. 사진 경력 삼십 년. 흑백 인화는 반드시 직접 합니다.}}</p><p>{{<b>조수 하태식</b>. 2002년부터 일하고 있습니다. 홈페이지도 만듭니다.}}</p><p>{{촬영실은 1층, 암실은 지하에 있습니다. 창문이 없으니 구경은 말씀하시고 내려가 주세요.}}</p>`],
    ['갤러리', `<h3>갤러리</h3><div class="gal"><p><img src="%print0%" alt=""><small>경로잔치</small></p><p><img src="%group0%" alt=""><small>{{낙원빌라 야유회 손님 13분}}</small></p><p><img src="%x_camera%" alt=""><small>사장님 보물 1호</small></p></div>`],
    ['촬영 안내', `<h3>촬영 안내</h3><table><tr><th>증명사진</th><td>8매 5,000원</td></tr><tr><th>가족사진</th><td>전화 문의</td></tr><tr><th>흑백 인화</th><td>장당 3,000원, 사흘 걸립니다</td></tr></table><p>쉬는 날: 일요일</p>`],
    ['방명록', `<h3>방명록</h3><div class="bk"><b>손님</b><small>2004.9.14</small>[[gb1]]</div><div class="bk"><b>조수 태식</b><small>2004.9.15</small>[[gb2]]</div><div class="bk"><b>손님</b><small>2004.10.2</small>[[gb3]]</div>`]] },
  dk: { skin: 'forum', name: '필름 동호회', menu: ['공지', '갤러리', '자료실', '장터'], on: 2, by: '은염곰', date: '2011.03.08 22:14', view: 1204, cm: ['저는 처음에 물 잠그는 걸 잊어서 아래층에 물이 샜어요.', '환기 꼭 하세요. 창 없는 방에서 오래 하면 머리 아픕니다.'], list: ['확대기 전구 어디서 구하나요', '유통기한 지난 인화지 써 본 후기', '{{안전등}} 색 비교'] },
  pk: { skin: 'blog', name: '법의학 상식', by: '어느 검시관의 노트', cats: ['시반', '사후 경직', '익사', '화재'], on: 2, date: '2017년 5월 2일', lead: '물가에서 시신이 발견되면 다들 익사라고 생각합니다. 하지만 확인해야 할 것이 하나 더 있습니다.', tag: '#익사 #골수검사 #법의학' },
  nw: { skin: 'press', name: '월천신문', menu: ['사회', '행정', '생활', '날씨'], date: '입력 2005.03.03 11:20', by: '사회부', rel: ['월천저수지 낚시 금지 구역 확대', '봄철 얼음 깨짐 주의'] },
  gm: { skin: 'gov', name: '월천구 구민 소식', menu: ['공지', '행사', '민원', '구정'], on: 1, dept: '문화체육과', date: '2004-09-20', img: 'print0', cap: '구민회관 대강당' },
  tm: { skin: 'qna', name: '묻고 답하기', by: '비공개', date: '2019.09.21 02:21', view: 13 },
  nv: { skin: 'land', name: '방 구하는 사람들', addr: '서울, 지하 1층 지상 3층', spec: [['매매', '-'], ['준공', '1983년'], ['세대', '13']], see: 13 },
  sp: { skin: 'blog', name: '사라진 직업들', by: '일하던 손을 기록합니다', cats: ['전화 교환원', '방직공', '버스 안내양', '식자공'], on: 1, date: '2015년 11월 19일', img: 'x_bobbin', lead: '열일곱에 상경해 스무 해를 공장에서 보낸 분을 만났습니다. 이름은 싣지 않기로 했습니다.', tag: '#방직공장 #구술기록' },
  un: { skin: 'forum', arch: '저장본 2009.08.09 23:58. 원문은 삭제되었습니다.', name: '방직 노동자 모임', menu: ['공지', '자유', '임금', '산재'], on: 1, by: '실밥', date: '2009.08.09 23:41', view: 87, cl: ['un3'], list: ['야간 수당 계산 도와주세요', '귀마개 지급 받으신 분', '[삭제된 글입니다]'] },
  sn: { skin: 'wx', name: '날씨 기록실' },
  sf: { skin: 'press', name: '월간 산업안전', menu: ['현장', '표창', '법령', '기고'], date: '2009년 9월호', by: '취재부', rel: ['여름철 온열 질환 예방 수칙', '끼임 사고, 덮개 하나로 막는다'] },
  ch: { skin: 'wiki', name: '모두의 백과', box: [['분류', '종교 단체'], ['시작', '1970년대'], ['근거지', '서울, 하남'], ['교주', '행방 미상']], toc: ['개요', '사업', '현황'] },
  nv2: { skin: 'land', name: '방 구하는 사람들', addr: '서울, 지하 1층 지상 3층', spec: [['매매', '-'], ['준공', '1983년'], ['용도', '직원 숙소']], see: 13 },
  ws: { skin: 'sns', name: '우리 동네 이야기', place: '백조세탁소', by: '새댁 일기', date: '2013년 10월 19일 오후 4:30', like: 12, cl: ['w3'] },
  jr: { skin: 'blog', name: '해경이의 가계부', by: '십 원까지 적습니다', cats: ['생활비', '받을 돈', '일기'], on: 2, date: '2013년 11월 5일 오후 5:48', lead: '오늘은 장부가 한 번에 맞았다. 기분이 좋다.', tag: '#가계부 #퇴근길' },
  dr: { skin: 'forum', name: '버스 기사 쉼터', menu: ['공지', '노선', '사는 얘기', '장터'], on: 2, by: '한내막차', date: '2013.11.15 02:07', view: 63, cl: ['r3'], list: ['겨울철 히터 냄새 없애는 법', '종점 휴게실 커피 기계 고장', '분실물은 다음 날 아침까지 맡아 주세요'] },
  kn: { skin: 'blog', name: '걸음 연구 노트', by: '사람은 저마다 다르게 걷는다', cats: ['평지', '계단', '신발'], on: 1, date: '2016년 3월 9일', lead: '얼굴이 찍히지 않은 영상에서도 읽을 수 있는 것이 있습니다.', tag: '#걸음걸이 #영상판독' },
  nv3: { skin: 'land', name: '방 구하는 사람들', addr: '서울, 지하 1층 지상 3층', spec: [['매매', '-'], ['준공', '1983년'], ['지하', '예배실']], see: 13 },
  fr: { skin: 'blog', name: '법의학 상식', by: '어느 검시관의 노트', cats: ['시반', '사후 경직', '익사', '화재'], on: 3, date: '2018년 1월 22일', lead: '불은 모든 것을 태우지만, 어디서 왔는지는 바닥에 적어 두고 갑니다.', tag: '#화재 #발화지점 #법의학' },
  ins: { skin: 'press', name: '월천신문', menu: ['사회', '행정', '생활', '날씨'], date: '입력 2016.05.09 10:05', by: '사회부', rel: ['오래된 여관 소방 점검 다시 한다', '3층 창문마다 쇠창살, 왜 못 떼나'] },
  qs: { skin: 'forum', name: '금연 십 년 모임', menu: ['다짐', '일지', '축하', '상담'], on: 2, by: '모임지기', date: '2014.04.13 09:00', view: 214, cl: ['q2', 'q3'], list: ['사흘째가 제일 힘드네요', '은단 어디서 사세요', '꿈에서 피웠는데 무효인가요'] },
  rule: { skin: 'gov', name: '감정서 작성 길잡이', menu: ['서식', '용어', '결재', '보관'], on: 2, dept: '감정관리과', date: '2015-01-06' },
  sea2: { skin: 'gov', name: '월천해변 관리사무소', menu: ['개장', '안전', '행사', '자료'], on: 3, dept: '해변안전팀', date: '2014-08-22', img: 'x_lamp', cap: '모래밭에서 수거한 등' },
  cb: { skin: 'gov', name: '생활안전 안내', menu: ['화재', '가스', '수해', '응급'], on: 1, dept: '생활안전과', date: '2018-11-26', img: 'x_stove', cap: '연통은 한 달에 한 번 확인하세요' },
  lc: { skin: 'sns', name: '우리 동네 이야기', place: '달빛잡화점 골목', by: '골목 끝집', date: '2018년 12월 24일 오전 7:12', like: 3, cl: ['lc2', 'lc3'] },
  fp: { skin: 'forum', name: '문구 수집가 모임', menu: ['자랑', '질문', '가게', '장터'], on: 2, by: '잉크자국', date: '2023.02.11 19:03', view: 58, cm: ['거기 주인 할아버지 졸고 계시던 거 기억나요.', '붓 세트도 있었죠. 그건 누가 사 갔을까요.'], list: ['단종된 잉크 색 정리', '학교 앞 문방구 지도'] },
  dy: { skin: 'ppl', name: '사람 찾기', cards: [['도윤석', '월천고등학교 2020년 졸업', '[[dy1]]']] },
  /* 낙원빌라 */
  el: { skin: 'church', name: '영원한 생명 교회', tabs: [
    ['인사말', `<h3>이곳에서는 아무도 죽지 않습니다</h3><p>{{1970년대, 한 사람이 꿈에서 부름을 들었습니다. 그날부터 영생교는 떠난 이의 이름을 부르고 있습니다.}}</p><p>{{일터는 낙원방직, 집은 낙원빌라. 우리는 함께 먹고 함께 잡니다.}}</p>`],
    ['제례', `<h3>이름을 부르는 날</h3>[[el1]][[el2]][[el3]]`],
    ['행사 안내', `<h3>행사 안내</h3><table><tr><th>{{8월 21일}}</th><td>{{월천해변 야유회 겸 제례. 열네 명 신청 완료}}</td></tr><tr><th>9월</th><td>모든 집회를 쉽니다</td></tr><tr><th>10월 31일</th><td>낙원빌라 지하 예배실. 돌아온 이들과 함께</td></tr></table>`],
    ['신도 게시판', `<h3>신도 게시판</h3><div class="bk"><b>윤미</b><small>2019.8.20</small><p>내일은 호준이도 같이 갑니다. 싫다는 걸 달랬어요.</p></div><div class="bk"><b>윤미</b><small>2019.9.12</small><p>호준이가 방에서 나오질 않네요. 누가 자꾸 말을 거나 봐요.</p></div>`]] },
  sea: { skin: 'gov', name: '월천해변 관리사무소', menu: ['개장', '안전', '행사', '자료'], on: 1, dept: '해변안전팀', date: '2019-08-22', img: 'x_whistle', cap: '파도가 높은 날에는 들어가지 마세요' },
  cic: { skin: 'blog', name: '도시 곤충 일기', by: '창문 밖의 여름', cats: ['매미', '귀뚜라미', '나방'], on: 0, date: '2019년 9월 24일', lead: '올해 마지막 매미 소리를 언제 들으셨나요. 저는 날짜를 적어 둡니다.', tag: '#매미 #여름끝' },
  uni: { skin: 'gov', name: '한내대학교 입학처', menu: ['수시', '정시', '합격자', '서식'], on: 2, dept: '미술학부', date: '2020-02-10' },
  ho: { skin: 'ppl', name: '사람 찾기', cards: [['김호준', '2001년생', '[[ho1]]'], ['김호준', '2001년생', '[[ho2]]']] },
  mn: { skin: 'press', name: '한강일보', menu: ['사회', '사건', '인물', '사설'], date: '입력 2020.10.21 09:00', by: '사회부', rel: ['낙원빌라 철거 또 미뤄져', '실종자 가족 "아직 기다린다"'] },
};
const SKIN = (() => {
  const nav = (m, on) => `<div class="sm">${m.map((x, i) => `<span class="${i === on ? 'on' : ''}">${x}</span>`).join('')}</div>`;
  const villa = `<svg viewBox="0 0 300 200" aria-hidden="true"><path fill="#b9c4c6" d="M0 0h300v200H0z"/><path fill="#8c9698" d="M0 170h300v30H0z"/><path fill="#9c6a54" d="M50 40h200v132H50z"/><path fill="#7f523f" d="M50 40h200v9H50zM50 84h200v4H50zM50 128h200v4H50z"/>${[0, 1, 2].map(r => [0, 1, 2, 3].map(c => c === 2 ? '' : `<path fill="${r === 1 && c === 3 ? '#f2d98a' : '#2f3f44'}" stroke="#dcd8cc" stroke-width="3" d="M${65 + c * 47} ${54 + r * 44}h28v22h-28z"/>`).join('')).join('')}<path fill="#3a2b25" d="M158 134h34v38h-34z"/><path fill="#16191a" d="M62 172h40v10H62z"/><text x="150" y="33" text-anchor="middle" font-size="15" font-weight="700" fill="#33393b">낙원빌라</text></svg>`;
  const body = (d, m) => lines(d.lines.filter(l => !m.cl?.includes(l[0]))), cl = (d, m) => m.cl ? lines(d.lines.filter(l => m.cl.includes(l[0]))) : (m.cm || []).map(c => `<p>${W(c)}</p>`).join('');
  const fig = m => m.img ? `<figure><img src="${IMG[m.img]}" alt=""><figcaption>${m.cap || ''}</figcaption></figure>` : '';
  const tabs = (m, i) => m.tabs.map((t, j) => `<button data-a="sub" data-v="${j}" aria-current="${i === j}">${t[0]}</button>`).join('');
  return {
    old: (d, m, i, h) => `<div class="hd"><img src="${IMG.x_camera}" alt=""><div><b>${m.name}</b><small>${m.since}</small></div></div><div class="col"><div class="mn">${tabs(m, i)}<p>오신 손님<br><b>${m.count}</b></p></div><div class="ct">${h(m.tabs[i][1])}</div></div><p class="ft">이 페이지는 800x600 화면에 맞추어 만들었습니다. 만든이 하태식</p>`,
    church: (d, m, i, h) => `<div class="hd"><b>${m.name}</b></div><div class="mn">${tabs(m, i)}</div><div class="ct">${h(m.tabs[i][1])}</div><p class="ft">떠난 이의 이름을 적어 보내 주세요. 대신 불러 드립니다.</p>`,
    forum: (d, m) => `${m.arch ? `<p class="arch">${m.arch}</p>` : ''}<div class="hd"><b>${m.name}</b>${nav(m.menu, m.on)}</div><h2>${d.title}</h2><p class="by"><b>${m.by}</b><span>${m.date}</span><span>조회 ${m.view}</span></p><div class="ct">${body(d, m)}</div><div class="cm"><b>댓글 ${m.cl ? m.cl.length : (m.cm || []).length}</b>${cl(d, m)}</div><div class="ls"><b>같은 게시판의 다른 글</b>${m.list.map(l => `<p>${l.replace(/{{(.*?)}}/g, (_, t) => W(t))}</p>`).join('')}</div>`,
    blog: (d, m) => `<div class="hd"><b>${m.name}</b><small>${m.by}</small></div><div class="col"><div class="ct"><small>${m.date}</small><h2>${d.title}</h2><p class="ld">${W(m.lead)}</p>${fig(m)}${body(d, m)}<p class="tg">${m.tag}</p></div><div class="mn"><b>글 분류</b>${m.cats.map((c, i) => `<span class="${i === m.on ? 'on' : ''}">${W(c)}</span>`).join('')}</div></div>`,
    gov: (d, m) => `<div class="hd"><b>${m.name}</b></div>${nav(m.menu, m.on)}<div class="ct"><h2>${d.title}</h2><table><tr><th>담당</th><td>${m.dept}</td><th>등록일</th><td>${m.date}</td></tr></table>${fig(m)}${body(d, m)}</div><p class="ft">${m.name}. 본 안내는 상업적으로 이용할 수 없습니다.</p>`,
    press: (d, m) => `<div class="hd"><b>${m.name}</b></div>${nav(m.menu, 0)}<div class="ct"><h2>${d.title}</h2><p class="by"><span>${m.date}</span><span>${m.by}</span></p>${body(d, m)}<div class="ls"><b>관련 기사</b>${m.rel.map(r => `<p>${r}</p>`).join('')}</div></div>`,
    qna: (d, m) => `<div class="hd"><b>${m.name}</b></div><div class="q"><i>질문</i><h2>${d.title}</h2><p class="by"><span>${m.by}</span><span>${m.date}</span><span>조회 ${m.view + (!!C().final)}</span></p>${lines(d.lines.slice(0, 1))}</div><div class="a"><i>답변 ${+(!!C().final)}</i>${lines(d.lines.slice(1))}</div>`,
    land: (d, m) => `<div class="hd"><b>${m.name}</b></div><div class="col">${villa}<div class="ct"><h2>${d.title}</h2><p>${m.addr}</p><table>${m.spec.map(s => `<tr><th>${s[0]}</th><td>${s[1]}</td></tr>`).join('')}</table></div></div>${body(d, m)}<p class="see">지금 ${m.see}명이 이 집을 보고 있습니다</p>`,
    wiki: (d, m) => `<div class="hd"><b>${m.name}</b><small>편집이 잠긴 문서입니다</small></div><div class="ct"><table class="bx"><caption>${d.title}</caption>${m.box.map(b => `<tr><th>${b[0]}</th><td>${b[1]}</td></tr>`).join('')}</table><h2>${d.title}</h2><div class="toc"><b>목차</b>${m.toc.map((t, i) => `<span>${i + 1}. ${t}</span>`).join('')}</div>${d.lines.map((l, i) => `<h3>${i + 1}. ${m.toc[i]}</h3>${lines([l])}`).join('')}</div>`,
    wx: (d, m) => `<div class="hd"><b>${m.name}</b></div><h2>${d.title}</h2><div class="cal">${['일', '월', '화', '수', '목', '금', '토'].map(x => `<b>${x}</b>`).join('')}${'<i></i>'.repeat(6)}${[...Array(31)].map((_, i) => `<span class="${i === 6 ? 'on' : ''}"><b>${i + 1}</b>${(29.2 + (i * 37 % 41) / 10 + (i === 6 ? 31.4 - 29.2 - (6 * 37 % 41) / 10 : 0)).toFixed(1)}</span>`).join('')}</div>${body(d, m)}`,
    sns: (d, m) => `<div class="hd"><b>${m.name}</b></div><div class="q"><p class="by"><b>${m.by}</b><span>${m.date}</span></p><p>${W(m.place)}</p><h2>${d.title}</h2>${body(d, m)}<p class="see">공감 ${m.like}</p></div><div class="cm">${cl(d, m)}</div>`,
    ppl: (d, m, i, h) => `<div class="hd"><b>${m.name}</b></div>${m.cards.map(c => `<div class="card"><svg viewBox="0 0 60 60" aria-hidden="true"><path fill="#c3cdd0" d="M0 0h60v60H0z"/><circle cx="30" cy="23" r="11" fill="#8a989c"/><path fill="#8a989c" d="M9 60q2-22 21-22t21 22z"/></svg><div><b>${c[0]}</b><small>${c[1]}</small>${h(c[2])}</div></div>`).join('')}`,
  };
})();
function vSite(d) {
  // 껍데기에 이미 나오는 글쓴이와 날짜는 화면에서만 뺀다
  d = { ...d, lines: d.lines.map(l => [l[0], l[1].replace(/^(댓글|답변|손님|조수 태식): /, '').replace(/ \(\d{4}\.[^)]*\)$/, '')]) };
  const m = SITES[d.id], h = s => s.replace(/%(\w+)%/g, (_, n) => IMG[n]).replace(/{{(.*?)}}/g, (_, t) => t.split(/(<[^>]+>)/).map(x => x[0] === '<' ? x : W(x)).join('')).replace(/\[\[(\w+)]]/g, (_, id) => lines(d.lines.filter(l => l[0] === id)));
  return `<div class="scr"><div class="bar"><span class="tb1">${m.name}</span><p><button data-a="open" data-v="web:" aria-label="검색 결과로 돌아가기">←</button><span>${d.url.replace(/ \/ /g, '/')}</span></p></div><div class="site s-${m.skin}">${SKIN[m.skin](d, m, K().sub || 0, h)}</div></div>`;
}
