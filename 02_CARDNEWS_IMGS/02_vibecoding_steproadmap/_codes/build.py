"""카드뉴스 HTML 생성 + 렌더 (vibecoding_course / step roadmap 디자인)
사용: python3 build.py   → _codes/*.html 생성 후 상위 폴더에 01.jpg ~ 08.jpg 렌더
톤: 비개발자 대상, 친근·실용·단계별 → 밝은 종이 배경 + 코랄 포인트 + 3단계 로드맵 진행 표시
"""
import subprocess, pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TOTAL = 8

INK = "#1D1B26"
ACC = "#FF5B37"
PAPER = "#FAF6EE"

CSS = f"""
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css');
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:1080px; height:1080px; overflow:hidden; }}
body {{
  font-family:'Pretendard Variable','Apple SD Gothic Neo',sans-serif;
  background:{PAPER}; color:{INK}; word-break:keep-all; letter-spacing:-0.02em; position:relative;
}}
.bg-dots {{ position:absolute; inset:0;
  background-image:radial-gradient(rgba(29,27,38,.09) 2px, transparent 2px);
  background-size:36px 36px; background-position:18px 18px; }}
.blob {{ position:absolute; right:-160px; top:-160px; width:520px; height:520px; border-radius:50%;
  background:radial-gradient(circle, rgba(255,91,55,.16), rgba(255,91,55,0) 70%); }}
.card {{ position:absolute; inset:0; padding:84px 92px 80px; display:flex; flex-direction:column; }}
.top {{ display:flex; justify-content:space-between; align-items:center; position:relative; }}
.eyebrow {{ display:inline-flex; align-items:center; gap:12px; font-size:28px; font-weight:800;
  color:{ACC}; background:rgba(255,91,55,.1); padding:12px 24px; border-radius:999px; }}
.eyebrow.solid {{ background:{ACC}; color:#fff; }}
.page {{ font-size:24px; font-weight:700; color:rgba(29,27,38,.4); font-variant-numeric:tabular-nums; }}
.page b {{ color:{INK}; }}
.main {{ flex:1; display:flex; flex-direction:column; justify-content:center; position:relative; }}
h1 {{ font-weight:850; line-height:1.24; letter-spacing:-0.04em; }}
.hl {{ color:{ACC}; }}
.ul {{ background:linear-gradient(transparent 62%, rgba(255,91,55,.25) 62%); }}
.body {{ font-size:32px; line-height:1.6; font-weight:500; color:rgba(29,27,38,.72); position:relative; }}
.body strong {{ color:{INK}; font-weight:750; }}
.foot {{ position:relative; display:flex; justify-content:space-between; align-items:center;
  margin-top:40px; padding-top:26px; border-top:2px dashed rgba(29,27,38,.16);
  font-size:22px; font-weight:700; color:rgba(29,27,38,.42); letter-spacing:0.01em; }}

/* roadmap */
.road {{ display:flex; align-items:center; }}
.node {{ display:flex; align-items:center; gap:14px; padding:14px 26px 14px 14px; border-radius:999px;
  background:#fff; border:2.5px solid rgba(29,27,38,.12); font-size:27px; font-weight:800; color:rgba(29,27,38,.4); white-space:nowrap; }}
.node i {{ font-style:normal; width:44px; height:44px; border-radius:50%; display:flex; align-items:center; justify-content:center;
  background:rgba(29,27,38,.08); color:rgba(29,27,38,.45); font-size:22px; font-weight:900; }}
.node.done {{ color:{INK}; border-color:rgba(29,27,38,.25); }}
.node.done i {{ background:{INK}; color:#fff; }}
.node.on {{ background:{ACC}; border-color:{ACC}; color:#fff; box-shadow:0 14px 30px rgba(255,91,55,.32); }}
.node.on i {{ background:#fff; color:{ACC}; }}
.link {{ flex:1; height:4px; margin:0 10px; min-width:26px;
  background-image:linear-gradient(90deg, rgba(29,27,38,.25) 50%, transparent 50%); background-size:16px 4px; }}
.link.done {{ background:{INK}; }}

.chip {{ display:inline-block; padding:10px 22px; border-radius:14px; background:#fff;
  border:2px solid rgba(29,27,38,.12); font-size:26px; font-weight:750; color:{INK}; }}
"""

STEPS = ["웹페이지", "웹서비스", "앱"]


def road(cur, all_done=False):
    """cur: 0-based current step index (-1 = none)"""
    parts = []
    for i, name in enumerate(STEPS):
        if all_done or i < cur:
            cls, mark = "done", "✓"
        elif i == cur:
            cls, mark = "on", str(i + 1)
        else:
            cls, mark = "", str(i + 1)
        parts.append(f'<div class="node {cls}"><i>{mark}</i>{name}</div>')
        if i < len(STEPS) - 1:
            lc = "done" if (all_done or i < cur) else ""
            parts.append(f'<div class="link {lc}"></div>')
    return f'<div class="road">{"".join(parts)}</div>'


def page(n, eyebrow, main, body, foot_right="처음하는 클로드코드", solid=False):
    return f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="bg-dots"></div><div class="blob"></div><div class="card">
<div class="top"><div class="eyebrow{' solid' if solid else ''}">{eyebrow}</div><div class="page"><b>{n:02d}</b> / {TOTAL:02d}</div></div>
<div class="main">{main}</div>
<div class="body">{body}</div>
<div class="foot"><span>잔재미코딩 · 바이브코딩</span><span>{foot_right}</span></div>
</div></body></html>"""


cards = []

# 01 cover
cards.append(page(1, "비개발자를 위한 바이브코딩", f"""
<h1 style="font-size:100px">코딩 몰라도<br>내 서비스 오픈,<br><span class="hl">3단계</span>면 된다</h1>
<div style="margin-top:56px">{road(-1)}</div>""",
"<p>웹페이지 → 결제까지 되는 웹서비스 → 앱.</p>"
"<p>순서대로만 가면 <strong>1인 개발도 충분히 가능하다.</strong></p>", solid=True))

# 02
cards.append(page(2, "시작 전에", f"""
<div style="display:inline-block;align-self:flex-start;background:#fff;border:2.5px solid rgba(29,27,38,.12);
  border-radius:28px 28px 28px 6px;padding:26px 36px;font-size:40px;font-weight:750;margin-bottom:40px;
  box-shadow:0 10px 24px rgba(29,27,38,.06)">"AI야, 만들어 줘" <span style="color:rgba(29,27,38,.35)">…?</span></div>
<h1 style="font-size:76px">그것만으로는<br><span class="hl">금방 막힌다</span></h1>""",
"<p>코딩을 몰라도 서비스를 만들 수 있는 시대다.</p>"
"<p>하지만 막연히 맡기면 어디서 꼬였는지조차 모르게 된다.</p>"
"<p><strong>필요한 건 거창한 실력보다 <span class=\"ul\">'순서'</span>다.</strong></p>"))

# 03 STEP 1
cards.append(page(3, "STEP 1. 가벼운 웹", f"""
{road(0)}
<h1 style="font-size:74px;margin-top:64px">웹페이지 하나 만들어<br><span class="hl">인터넷에 올려 보기</span></h1>""",
"<p>클로드코드 설치부터 시작해</p>"
"<p>세련된 웹페이지를 만들고 무료로 공개해 본다.</p>"
"<p><strong>\"내가 만든 게 진짜 열린다\"는 경험이 첫 단추다.</strong></p>"))

# 04 STEP 2
cards.append(page(4, "STEP 2. 웹서비스", f"""
{road(1)}
<h1 style="font-size:70px;margin-top:56px">회원가입·로그인·결제까지<br><span class="hl">되는 웹서비스</span></h1>
<div style="display:flex;gap:14px;margin-top:34px;flex-wrap:wrap">
  <span class="chip">Supabase · 회원관리</span><span class="chip">토스 · 결제</span><span class="chip">CLAUDE.md · 서브에이전트</span>
</div>""",
"<p>Supabase로 회원관리를, 토스로 결제를 붙인다.</p>"
"<p>CLAUDE.md·서브에이전트로 AI가 길을 잃지 않게 잡아 주면</p>"
"<p><strong>이 구조 위에 기능을 더해 웬만한 서비스를 완성할 수 있다.</strong></p>"))

# 05 STEP 3
cards.append(page(5, "STEP 3. 앱", f"""
{road(2)}
<h1 style="font-size:70px;margin-top:64px">앱스토어 등록 없이,<br><span class="hl">웹으로 가장 빠르게</span><br>앱 만들기</h1>""",
"<p>이미 만든 웹 위에서 앱으로 확장한다.</p>"
"<p>복잡한 심사·배포 절차 없이도</p>"
"<p><strong>휴대폰에서 쓰는 내 앱을 띄울 수 있다.</strong></p>"))

# 06 habit: Claude Code + Codex, verify loop
tool = lambda name, sub, bg, fg: f"""<div style="flex:1;background:{bg};color:{fg};border-radius:28px;padding:30px 28px;
  border:2.5px solid rgba(29,27,38,.12);white-space:nowrap"><div style="font-size:36px;font-weight:850;letter-spacing:-0.03em">{name}</div>
  <div style="font-size:24px;font-weight:600;opacity:.65;margin-top:6px">{sub}</div></div>"""
cards.append(page(6, "3단계를 관통하는 습관", f"""
<h1 style="font-size:64px">클로드코드와 코덱스를 나눠 쓰고,<br><span class="hl">반복해서 검증하라</span></h1>
<div style="display:flex;align-items:center;gap:18px;margin-top:48px">
  {tool("Claude Code", "AI ①", INK, "#fff")}
  <div style="font-size:44px;font-weight:900;color:{ACC}">+</div>
  {tool("Codex", "AI ②", "#fff", INK)}
  <div style="font-size:44px;font-weight:900;color:{ACC}">→</div>
  <div style="flex:1;background:{ACC};color:#fff;border-radius:28px;padding:30px 28px;white-space:nowrap;border:2.5px solid {ACC}">
    <div style="font-size:36px;font-weight:850">↻ 검증</div><div style="font-size:24px;font-weight:600;opacity:.85;margin-top:6px">확인하고 고치기</div></div>
</div>""",
"<p>두 AI를 역할에 맞게 함께 쓰고,</p>"
"<p>AI가 만든 결과를 그대로 믿지 말고 확인하며 고쳐 나간다.</p>"
"<p><strong>이게 1인 개발자가 실제로 서비스를 여는 방법이다.</strong></p>"))

# 07 cases
case = lambda who, what, prod: f"""<div style="flex:1;background:#fff;border-radius:28px;padding:40px 30px;border:2.5px solid rgba(29,27,38,.1);
  box-shadow:0 12px 28px rgba(29,27,38,.06);display:flex;flex-direction:column;gap:14px">
  <div style="font-size:26px;font-weight:800;color:{ACC}">{who}</div>
  <div style="font-size:38px;font-weight:850;letter-spacing:-0.03em;line-height:1.15">{prod}</div>
  <div style="font-size:26px;font-weight:600;color:rgba(29,27,38,.55);line-height:1.45">{what}</div></div>"""
cards.append(page(7, "실제로 해낸 사람들", f"""
<h1 style="font-size:70px">60대도, 현직 교사도,<br><span class="hl">비개발자도 출시했다</span></h1>
<div style="display:flex;gap:20px;margin-top:50px">
  {case("60대 수강생", "2개월 만에<br>서비스 출시", "HAiMUSIC")}
  {case("현직 교사", "영어 학습<br>서비스", "ChatBridge")}
  {case("비개발자", "직접 만든<br>iOS 앱", "RecipeSoup")}
</div>""", ""))

# 08 cta
cards.append(page(8, "아이디어를 서비스로", f"""
{road(-1, all_done=True)}
<h1 style="font-size:78px;margin-top:60px">웹 → 웹서비스 → 앱,<br><span class="hl">한 단계씩 따라가 보자</span></h1>""",
"<p>잔재미코딩의 바이브코딩 입문 강의가 이 흐름을 그대로 다룬다.</p>"
"<p>어떻게 시작하는지 궁금하다면</p>"
f'<p style="margin-top:22px"><span style="display:inline-block;background:{ACC};color:#fff;font-weight:850;font-size:36px;padding:18px 38px;border-radius:999px;box-shadow:0 14px 30px rgba(255,91,55,.32)">fun-coding.org →</span></p>',
foot_right="FUN-CODING.ORG", solid=True))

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
