"""why_claudecode_cards.txt → 1080x1080 JPG (터미널 창 콘셉트, before_after)"""
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TOTAL = 7
ACC = "#D9673E"

CSS = """
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css');
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700;800&display=swap');
* { margin:0; padding:0; box-sizing:border-box; }
html,body { width:1080px; height:1080px; overflow:hidden; }
body { font-family:'Pretendard Variable','Apple SD Gothic Neo',sans-serif; background:#F2ECE2;
  color:#211D1A; word-break:keep-all; letter-spacing:-0.02em; position:relative; }
.grid { position:absolute; inset:0;
  background-image:linear-gradient(rgba(33,29,26,.045) 1px, transparent 1px),
                   linear-gradient(90deg, rgba(33,29,26,.045) 1px, transparent 1px);
  background-size:54px 54px; }
.mono { font-family:'JetBrains Mono','Pretendard Variable',ui-monospace,Menlo,monospace; letter-spacing:0; }
.win { position:absolute; left:60px; top:60px; right:60px; bottom:60px; border-radius:28px;
  background:#FFFDF9; border:2px solid rgba(33,29,26,.14);
  box-shadow:0 24px 0 -6px rgba(33,29,26,.07), 0 30px 60px rgba(33,29,26,.10);
  display:flex; flex-direction:column; overflow:hidden; }
.bar { height:70px; flex:none; display:flex; align-items:center; padding:0 30px; gap:12px;
  border-bottom:2px solid rgba(33,29,26,.08); background:#F8F3EB; }
.dot { width:18px; height:18px; border-radius:50%; }
.d1{background:#F0625B}.d2{background:#F6BE4F}.d3{background:#5CC461}
.path { margin-left:18px; font-size:21px; font-weight:700; color:rgba(33,29,26,.45); }
.page { margin-left:auto; font-size:21px; font-weight:700; color:rgba(33,29,26,.38); }
.page b { color:#211D1A; }
.inner { flex:1; padding:62px 70px 54px; display:flex; flex-direction:column; }
.eyebrow { align-self:flex-start; font-size:25px; font-weight:800; color:__ACC__;
  background:rgba(217,103,62,.10); padding:11px 22px; border-radius:12px; }
.eyebrow::before { content:'> '; opacity:.7; }
.main { flex:1; display:flex; flex-direction:column; justify-content:center; }
h1 { font-weight:850; line-height:1.26; letter-spacing:-0.045em; font-size:66px; }
.hl { color:__ACC__; }
.ul { background:linear-gradient(transparent 64%, rgba(217,103,62,.24) 64%); }
.body { font-size:31px; line-height:1.62; font-weight:500; color:rgba(33,29,26,.70); margin-top:38px; }
.body strong { color:#211D1A; font-weight:750; }
.foot { display:flex; justify-content:space-between; align-items:center; font-size:20px; font-weight:700;
  color:rgba(33,29,26,.38); padding-top:22px; border-top:2px dashed rgba(33,29,26,.12); }
.cursor { display:inline-block; width:.5em; height:1em; background:__ACC__; vertical-align:-0.12em; margin-left:6px; }

/* dark (BEFORE) */
.dark .win { background:#1D1B19; border-color:#1D1B19; }
.dark .bar { background:#2A2724; border-bottom-color:rgba(255,255,255,.06); }
.dark .path,.dark .page { color:rgba(255,255,255,.38); } .dark .page b { color:#fff; }
.dark h1 { color:#F4EFE8; } .dark .body { color:rgba(244,239,232,.62); }
.dark .body strong { color:#F4EFE8; }
.dark .eyebrow { color:#9A948D; background:rgba(255,255,255,.07); }
.dark .foot { color:rgba(255,255,255,.3); border-top-color:rgba(255,255,255,.1); }
.log { font-size:21px; line-height:1.75; color:rgba(244,239,232,.38); margin-bottom:34px; }
.log .err { color:#E8736A; } .log .p { color:rgba(244,239,232,.7); }

/* chips */
.chips { display:flex; flex-wrap:nowrap; gap:10px; margin-bottom:40px; }
.chip { display:flex; align-items:center; gap:9px; padding:11px 16px 11px 11px; border-radius:14px;
  background:#fff; border:2px solid rgba(33,29,26,.1); font-size:23px; white-space:nowrap; font-weight:750; }
.chip i { font-style:normal; font-size:15px; font-weight:800; color:#fff; padding:6px 9px; border-radius:8px; }
.swap { display:flex; align-items:center; gap:22px; margin-bottom:44px; font-size:30px; font-weight:800; }
.swap .old { color:rgba(33,29,26,.38); text-decoration:line-through; text-decoration-thickness:3px;
  padding:14px 24px; border-radius:14px; background:rgba(33,29,26,.05); }
.swap .arrow { color:__ACC__; font-size:34px; }
.swap .new { color:#fff; background:__ACC__; padding:14px 26px; border-radius:14px;
  box-shadow:0 12px 26px rgba(217,103,62,.3); }
.term { background:#1D1B19; border-radius:18px; padding:26px 30px; font-size:22px; line-height:1.8;
  color:rgba(244,239,232,.8); margin-bottom:40px; }
.term .ok { color:#7DD07F; } .term .pr { color:__ACC__; }
.flow { display:flex; align-items:center; gap:14px; margin-bottom:44px; }
.step { padding:16px 24px; border-radius:14px; font-size:27px; font-weight:800; white-space:nowrap;
  background:#fff; border:2px solid rgba(33,29,26,.12); }
.step.done { background:#211D1A; color:#fff; border-color:#211D1A; }
.step.on { background:__ACC__; color:#fff; border-color:__ACC__; box-shadow:0 12px 26px rgba(217,103,62,.3); }
.fa { font-size:28px; font-weight:800; color:rgba(33,29,26,.35); }
.btn { display:inline-block; background:__ACC__; color:#fff; font-weight:850; font-size:36px;
  padding:20px 40px; border-radius:16px; box-shadow:0 14px 30px rgba(217,103,62,.32); }
""".replace("__ACC__", ACC)


def page(n, eyebrow, main, body="", dark=False, path="~/내-업무"):
    return f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body class="{'dark' if dark else ''}"><div class="grid"></div>
<div class="win">
  <div class="bar"><span class="dot d1"></span><span class="dot d2"></span><span class="dot d3"></span>
    <span class="path mono">{path} — claude</span>
    <span class="page mono"><b>{n:02d}</b> / {TOTAL:02d}</span></div>
  <div class="inner">
    <div class="eyebrow">{eyebrow}</div>
    <div class="main">{main}{f'<div class="body">{body}</div>' if body else ''}</div>
    <div class="foot"><span>클로드코드 입문 · 업무부터</span><span class="mono">FUN-CODING.ORG</span></div>
  </div>
</div></body></html>"""


cards = []

# 01 cover
cards.append(page(1, "클로드코드 입문자에게", f"""
<div class="mono" style="font-size:26px;font-weight:700;color:rgba(33,29,26,.42);margin-bottom:30px">$ claude<span class="cursor"></span></div>
<h1 style="font-size:84px;line-height:1.22">클로드코드,<br>바이브코딩부터<br>하니까 <span class="hl ul">어려웠던 거다</span></h1>""",
"시작 순서만 바꿔도 훨씬 쉬워진다.<br><strong>코딩 말고 내 업무부터</strong> 맡겨 보자."))

# 02 BEFORE (dark)
cards.append(page(2, "BEFORE", """
<div class="log mono"><div class="p">$ 앱 만들어 줘</div><div>› npm install ... deploying to server</div>
<div class="err">✗ Error: port 3000 already in use</div><div class="err">✗ ENV not set: DATABASE_URL</div></div>
<h1>"앱 만들어 줘"로<br>시작했다가 <span style="color:#E8736A">금방 막힌다</span></h1>""",
"까만 터미널 화면은 좀처럼 익숙해지지 않고,<br>서버·배포 같은 IT 지식이 계속 튀어나온다.<br>"
"그러다 <strong>\"역시 나랑은 안 맞나\"</strong> 하고 손을 놓게 된다.",
dark=True, path="~/my-app"))

# 03 관점 바꾸기
cards.append(page(3, "관점 바꾸기", """
<div class="swap"><span class="old">개발 도구</span><span class="arrow">→</span><span class="new">일 잘하는 비서</span></div>
<h1>개발 도구가 아니라<br><span class="hl ul">'일 잘하는 비서'</span>로 쓰자</h1>""",
"클로드코드는 코딩만 하는 도구가 아니다.<br><strong>내 컴퓨터의 파일을 읽고, 만들고, 고쳐 준다.</strong><br>"
"그래서 매일 하는 업무에 바로 쓸 수 있다."))

# 04 AFTER
chips = [("XLS", "#2E8B57", "엑셀"), ("DOC", "#3A6FD8", "문서"), ("PPT", "#D9673E", "슬라이드"),
         ("JPG", "#8A5CD0", "카드뉴스"), ("MP4", "#211D1A", "영상")]
chip_html = "".join(f'<span class="chip"><i class="mono" style="background:{c}">{t}</i>{n}</span>' for t, c, n in chips)
cards.append(page(4, "AFTER", f"""
<div class="chips">{chip_html}</div>
<h1>엑셀·문서·슬라이드,<br>카드뉴스·<span class="hl ul">영상까지</span></h1>""",
"데이터 정리한 엑셀, 보고서 문서, 발표 슬라이드,<br>지금 보는 이런 카드뉴스, 짧은 영상까지.<br>"
"<strong>평소 하던 일을 말로 시키면 결과물이 나온다.</strong>"))

# 05 익숙해지는 과정
cards.append(page(5, "익숙해지는 과정", """
<div class="term mono"><div><span class="pr">›</span> 이 폴더 매출 엑셀 정리해 줘</div><div class="ok">✓ sales_summary.xlsx 생성</div>
<div><span class="pr">›</span> 차트 색만 바꿔 줘</div><div class="ok">✓ 수정 완료</div></div>
<h1>업무에 쓰다 보면 터미널이<br><span class="hl ul">저절로 손에 붙는다</span></h1>""",
"매일 쓰다 보면 명령 내리는 법, 고치는 법이 몸에 익는다.<br>"
"어려워 보이던 화면도 어느새 <strong>'내 작업 공간'</strong>이 된다."))

# 06 그다음 단계
cards.append(page(6, "그다음 단계", """
<div class="flow"><span class="step done">업무 자동화</span><span class="fa">→</span><span class="step on">바이브코딩</span>
<span class="fa">→</span><span class="step">업무·부업·사업</span></div>
<h1>익숙해진 뒤에<br><span class="hl ul">바이브코딩으로</span> 넘어가면 된다</h1>""",
"업무 자동화로 감을 잡은 뒤 조금씩 영역을 넓혀 보자.<br>"
"그러면 <strong>업무에도, 부업에도, 사업에도</strong><br>조금씩 실제 도움이 되기 시작한다."))

# 07 CTA
cards.append(page(7, "포기하기 전에", f"""
<h1 style="font-size:80px">어렵다면,<br><span class="hl ul">업무부터</span> 써 보자</h1>""",
"업무 자동화 → 바이브코딩으로 이어지는 흐름이 궁금하다면<br>"
"<strong>잔재미코딩 클로드코드 강의</strong>를 참고해 보자."
'<div style="margin-top:34px"><span class="btn mono">fun-coding.org →</span></div>'))

for i, html in enumerate(cards, 1):
    h = HERE / f"{i:02d}.html"
    h.write_text(html, encoding="utf-8")
    png = HERE / f"_tmp_{i:02d}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--window-size=1080,1080",
                    "--virtual-time-budget=6000", f"--screenshot={png}", h.as_uri()],
                   check=True, capture_output=True)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "92",
                    str(png), "--out", str(OUT / f"{i:02d}.jpg")], check=True, capture_output=True)
    png.unlink()
    print("rendered", i)
