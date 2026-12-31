"""카드뉴스 HTML 생성 + 렌더 (newsletter_20260417 / stat impact 디자인)
사용: python3 build.py   → _codes/*.html 생성 후 상위 폴더에 01.jpg ~ 07.jpg 렌더
"""
import os, subprocess, pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TOTAL = 7

CSS = """
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css');
* { margin:0; padding:0; box-sizing:border-box; }
html,body { width:1080px; height:1080px; overflow:hidden; }
body {
  font-family:'Pretendard Variable','Apple SD Gothic Neo',sans-serif;
  background:#0E1726; color:#F4F1EA; word-break:keep-all; letter-spacing:-0.02em;
  position:relative;
}
.card { position:absolute; inset:0; padding:92px 96px 88px; display:flex; flex-direction:column; }
.bg-grid { position:absolute; inset:0;
  background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),
                   linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);
  background-size:54px 54px; }
.top { display:flex; justify-content:space-between; align-items:center; position:relative; }
.eyebrow { font-size:30px; font-weight:700; color:#FFB547; display:flex; align-items:center; gap:16px; }
.eyebrow::before { content:''; width:44px; height:4px; background:#FFB547; border-radius:2px; }
.page { font-size:24px; font-weight:600; color:rgba(244,241,234,.45); font-variant-numeric:tabular-nums; }
.page b { color:#F4F1EA; }
.main { flex:1; display:flex; flex-direction:column; justify-content:center; position:relative; }
h1 { font-weight:800; line-height:1.22; letter-spacing:-0.035em; }
.hl { color:#FFB547; }
.body { font-size:33px; line-height:1.6; font-weight:500; color:rgba(244,241,234,.82); position:relative; }
.body p + p { margin-top:6px; }
.body strong { color:#F4F1EA; font-weight:700; }
.src { font-size:24px; color:rgba(244,241,234,.45); margin-top:18px; }
.foot { position:relative; display:flex; justify-content:space-between; align-items:center;
  margin-top:44px; padding-top:28px; border-top:2px solid rgba(244,241,234,.12);
  font-size:22px; font-weight:600; color:rgba(244,241,234,.4); letter-spacing:0.02em; }
.dots { display:grid; gap:14px; }
.dot { border-radius:50%; background:rgba(244,241,234,.16); }
.dot.on { background:#FFB547; box-shadow:0 0 30px rgba(255,181,71,.55); }
"""

def page(n, eyebrow, main, body, foot_right="TALENT STACK"):
    return f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="bg-grid"></div><div class="card">
<div class="top"><div class="eyebrow">{eyebrow}</div><div class="page"><b>{n:02d}</b> / {TOTAL:02d}</div></div>
<div class="main">{main}</div>
<div class="body">{body}</div>
<div class="foot"><span>잔재미코딩 뉴스레터</span><span>{foot_right}</span></div>
</div></body></html>"""

def dots(cols, total, on_idx, size, gap=14):
    cells = "".join(f'<div class="dot{" on" if i in on_idx else ""}" style="width:{size}px;height:{size}px"></div>' for i in range(total))
    return f'<div class="dots" style="grid-template-columns:repeat({cols},{size}px);gap:{gap}px">{cells}</div>'

cards = []

# 01 cover
cards.append(page(1, "제로베이스 시대", f"""
<div style="display:flex;justify-content:space-between;align-items:center;gap:40px">
  <div>
    <div style="font-size:120px;font-weight:800;line-height:1;letter-spacing:-0.05em">25%<span style="color:rgba(244,241,234,.35);font-weight:500"> ×</span></div>
    <div style="font-size:120px;font-weight:800;line-height:1.05;letter-spacing:-0.05em">25%<span style="color:rgba(244,241,234,.35);font-weight:500"> =</span></div>
    <div style="font-size:150px;font-weight:900;line-height:1.05;letter-spacing:-0.05em;color:#FFB547">6.25%</div>
    <div style="font-size:34px;font-weight:700;margin-top:10px;color:rgba(244,241,234,.7)">상위 6.25%</div>
  </div>
  {dots(4, 16, {5}, 50, 18)}
</div>""",
"<p>세계 최고가 될 필요는 없다.</p><p>상위 25%를 두 번 곱하면, <strong>16명 중 1명</strong>이 된다.</p>"))

# 02
cards.append(page(2, "지금 일어나는 일", """
<h1 style="font-size:84px">경력이 길든 짧든,<br><span class="hl">지금은 다 신입이다</span></h1>""",
"<p>비전공자가 마케팅을 하고, 변호사 없이 소송을 한다.</p>"
"<p>회계 업계에서는 신입 자리를 AI가 대신하기 시작했다.</p>"
"<p><strong>AI 때문에 모두가 다시 같은 출발선에 섰다.</strong></p>"))

# 03
bar = lambda label, pct, w, color, txt: f"""
<div style="margin-bottom:26px">
  <div style="display:flex;justify-content:space-between;font-size:28px;font-weight:700;margin-bottom:12px"><span>{label}</span><span style="color:{color}">{txt}</span></div>
  <div style="height:22px;background:rgba(244,241,234,.1);border-radius:11px;overflow:hidden"><div style="width:{w}%;height:100%;background:{color};border-radius:11px"></div></div>
</div>"""
cards.append(page(3, "상위 0.1% vs 상위 25%", f"""
<h1 style="font-size:66px;margin-bottom:56px">한 분야 최고는 어렵지만,<br><span class="hl">상위 25%는 해볼 만하다</span></h1>
{bar("상위 0.1%", 0, 1.2, "rgba(244,241,234,.55)", "1만 시간 + 재능 + 운")}
{bar("상위 25%", 0, 25, "#FFB547", "꾸준함")}""",
"<p>상위 0.1%는 1만 시간에 재능과 운까지 필요하다.</p><p><strong>상위 25%는 꾸준히만 하면 닿을 수 있다.</strong></p>"))

# 04 1/4 -> 1/16 -> 1/64
def stage(frac, label, grid):
    return f"""<div style="display:flex;flex-direction:column;align-items:center;gap:22px">
  <div style="height:250px;display:flex;align-items:center">{grid}</div>
  <div style="font-size:72px;font-weight:900;color:#FFB547;letter-spacing:-0.04em;line-height:1">{frac}</div>
  <div style="font-size:26px;font-weight:600;color:rgba(244,241,234,.6)">{label}</div></div>"""
arrow = '<div style="font-size:56px;color:rgba(244,241,234,.35);font-weight:300;padding-bottom:90px">→</div>'
cards.append(page(4, "재능 스택 (Talent Stack)", f"""
<div style="display:flex;justify-content:space-between;align-items:flex-end">
  {stage("1/4", "한 분야", dots(2, 4, {0}, 70, 20))}{arrow}
  {stage("1/16", "두 분야", dots(4, 16, {5}, 38, 14))}{arrow}
  {stage("1/64", "세 분야", dots(8, 64, {27}, 22, 9))}
</div>""",
"<p>두 분야 상위 25%면 <strong>상위 6.25%</strong>. 세 분야면 <strong>상위 약 1.5%</strong>.</p>"
"<p>서로 거리가 먼 기술일수록 희소성은 기하급수로 커진다.</p>"))

# 05 Venn
venn = """
<div style="position:relative;width:420px;height:380px;flex-shrink:0">
  <div style="position:absolute;left:30px;top:0;width:240px;height:240px;border-radius:50%;border:3px solid rgba(244,241,234,.5);background:rgba(244,241,234,.05)"></div>
  <div style="position:absolute;left:150px;top:0;width:240px;height:240px;border-radius:50%;border:3px solid rgba(244,241,234,.5);background:rgba(244,241,234,.05)"></div>
  <div style="position:absolute;left:90px;top:120px;width:240px;height:240px;border-radius:50%;border:3px solid rgba(244,241,234,.5);background:rgba(244,241,234,.05)"></div>
  <div style="position:absolute;left:182px;top:142px;width:56px;height:56px;border-radius:50%;background:#FFB547;box-shadow:0 0 40px rgba(255,181,71,.7)"></div>
  <div style="position:absolute;left:60px;top:70px;font-size:25px;font-weight:700">그림</div>
  <div style="position:absolute;left:300px;top:70px;font-size:25px;font-weight:700">유머</div>
  <div style="position:absolute;left:160px;top:285px;font-size:25px;font-weight:700">회사 생활</div>
</div>"""
cards.append(page(5, "『딜버트』가 나온 교집합", f"""
<div style="display:flex;align-items:center;gap:40px">
  <h1 style="font-size:58px;line-height:1.3">평범한 그림<br>+ 평범한 유머<br>+ 회사 생활<br><span class="hl">= 『딜버트』</span></h1>
  {venn}
</div>""",
"<p>스콧 애덤스는 그림도, 유머도 최고가 아니었다.</p>"
"<p>셋을 모두 가진 사람이 드물었고, <strong>그 교집합에서 『딜버트』가 나왔다.</strong></p>"
'<p class="src">출처: 팀 페리스 『타이탄의 도구들』</p>'))

# 06 stack
blk = lambda t, bg, fg, w: f'<div style="width:{w}px;padding:34px 34px;border-radius:20px;background:{bg};color:{fg};font-size:42px;font-weight:800;text-align:center">{t}</div>'
cards.append(page(6, "지금 더하기 가장 쉬운 하나", f"""
<div style="display:flex;align-items:center;gap:56px">
  <div style="display:flex;flex-direction:column;align-items:center;gap:14px">
    {blk("+ AI 다루는 힘", "#FFB547", "#0E1726", 460)}
    {blk("내 경험·경력", "rgba(244,241,234,.12)", "#F4F1EA", 460)}
  </div>
  <h1 style="font-size:78px">= 나만의<br><span class="hl">재능 스택</span></h1>
</div>""",
"<p>이미 가진 경력 위에 클로드코드 같은 AI 활용 능력을 하나 더해 보자.</p>"
"<p><strong>문서·카드뉴스·영상부터 개발까지, 어떤 일에도 바로 붙는다.</strong></p>"))

# 07 cta
cards.append(page(7, "앞으로 1년이 중요하다", """
<h1 style="font-size:80px">제로베이스의 마음으로,<br><span class="hl">오늘 한 칸 더 쌓자</span></h1>""",
"<p>최고 하나보다 <strong>상위 25% 셋</strong>이 더 강하다.</p>"
"<p>AI와 IT 기본기를 쌓는 방법이 궁금하다면</p>"
'<p style="margin-top:22px"><span style="display:inline-block;background:#FFB547;color:#0E1726;font-weight:800;font-size:36px;padding:16px 34px;border-radius:999px">fun-coding.org →</span></p>',
foot_right="FUN-CODING.ORG"))

for i, html in enumerate(cards, 1):
    h = HERE / f"{i:02d}.html"
    h.write_text(html, encoding="utf-8")
    png = HERE / f"_tmp_{i:02d}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--window-size=1080,1080",
                    "--virtual-time-budget=5000", f"--screenshot={png}", h.as_uri()],
                   check=True, capture_output=True)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "92",
                    str(png), "--out", str(OUT / f"{i:02d}.jpg")], check=True, capture_output=True)
    png.unlink()
    print("rendered", i)
