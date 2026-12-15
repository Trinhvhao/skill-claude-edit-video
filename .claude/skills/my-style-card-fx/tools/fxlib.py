"""Card FX effect library: 17 effects for talking-head footage, drawn in a 1080x1920 stage.

Each effect is a dict entry in FX with:
  name_vi     Vietnamese name (what the user calls it)
  cut         needs the host cut out (RVM alpha video)   sticker: needs the white-outline sticker version
  defaults(D) default params for a window of D seconds (times are seconds from the window start)
  html(c)     markup inside the effect stage (c = Ctx)
  js          GSAP code; runs with: id, S (window start on the film), D, p (params), h (head {x, top}), reel (bool),
              q(s) -> '#'+id+s, and the page helpers P(), texts(), FI()
  sfx(c)      list of (local time, sound, gain)
"""
import math, random, html as H

W, HGT = 1080, 1920

ICON = {
    'play': '<svg viewBox="0 0 40 40"><path d="M14 10 L31 20 L14 30Z" fill="#fff"/></svg>',
    'burst': '<svg viewBox="0 0 40 40"><g stroke="#fff" stroke-width="4.2" stroke-linecap="round">'
             + ''.join(f'<line x1="20" y1="20" x2="{20 + 13 * math.cos(a * 0.3927):.1f}" y2="{20 + 13 * math.sin(a * 0.3927):.1f}"/>'
                       for a in range(0, 16, 2)) + '</g></svg>',
    'heart': '<svg viewBox="0 0 40 40"><path d="M20 32 C8 24 6 17 9.5 12.5 C13 8 18 9.5 20 13.5 C22 9.5 27 8 30.5 12.5 C34 17 32 24 20 32Z" fill="#fff"/></svg>',
    'note': '<svg viewBox="0 0 40 40"><path d="M16 27 V11 L30 8 V24" stroke="#fff" stroke-width="3.4" fill="none"/><circle cx="13" cy="27" r="4.5" fill="#fff"/><circle cx="27" cy="24" r="4.5" fill="#fff"/></svg>',
    'star': '<svg viewBox="0 0 40 40"><path d="M20 6 L24 16 L35 16 L26 23 L29 34 L20 27 L11 34 L14 23 L5 16 L16 16Z" fill="#fff"/></svg>',
    'chat': '<svg viewBox="0 0 40 40"><path d="M8 11 h24 v15 h-13 l-7 6 v-6 h-4z" fill="#fff"/></svg>',
    'bolt': '<svg viewBox="0 0 40 40"><path d="M22 5 L10 23 H19 L17 35 L30 16 H21Z" fill="#fff"/></svg>',
}
ICON_BG = {'play': '#2f6bff', 'burst': '#f26b3a', 'heart': 'linear-gradient(140deg,#ff5f9e,#ff3d6e)', 'note': '#151518',
           'star': 'linear-gradient(140deg,#ffcf3f,#ff9f1a)', 'chat': '#22c55e', 'bolt': '#7a3cff'}


def esc(s):
    return H.escape(str(s))


def clamp(v, a, b):
    return max(a, min(b, v))


def even(D, n, a=0.25, b=0.85):
    return [round(D * (a + (b - a) * i / max(1, n - 1)), 2) for i in range(n)]


# ----------------------------------------------------------------------------------------- CSS
CSS = r"""
.fx { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.frame { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:hidden; border-radius:var(--fr); background:#fff; z-index:5; }
.fill { position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; }
.fxpage { position:absolute; left:-200px; top:-200px; width:1480px; height:2320px; background-color:#f6f7fa;
  background-image:linear-gradient(#e4e7ee 2px,transparent 2px),linear-gradient(90deg,#e4e7ee 2px,transparent 2px); background-size:76px 76px; }
.cutw { position:absolute; left:0; top:0; width:1080px; height:1920px; filter:drop-shadow(0 30px 34px rgba(0,0,0,.30)); }
.vig { position:absolute; left:0; top:0; width:1080px; height:1920px; background:radial-gradient(ellipse 75% 60% at 50% 42%,transparent 55%,rgba(0,0,0,.28)); opacity:0; }
.grain { position:absolute; left:0; top:0; width:1080px; height:1920px; opacity:.35; mix-blend-mode:multiply;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' seed='5'/><feColorMatrix values='0 0 0 0 .3 0 0 0 0 .25 0 0 0 0 .15 0 0 0 .32 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"); }
.badge { position:absolute; left:48px; top:48px; z-index:60; padding:13px 28px; border-radius:999px; background:rgba(28,28,30,.82); color:#fff; font:700 42px "JetBrains Mono"; }
.badge.light { background:rgba(255,255,255,.92); color:#111; }

/* orbit */
.ring { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:visible; }
.ring .dash { fill:none; stroke:#7da2ff; stroke-width:5; stroke-dasharray:16 16; }
.orb { position:absolute; left:0; top:0; width:150px; height:150px; border-radius:40px; display:flex; align-items:center; justify-content:center; opacity:0; }
.orb svg { width:84px; height:84px; }

/* couch wall */
.cw-wall { background:linear-gradient(180deg,#f1e8d8,#e0d2ba); }
.cw-wall::after { content:""; position:absolute; inset:0; background:repeating-linear-gradient(90deg,rgba(0,0,0,.02) 0 4px,transparent 4px 66px); }
.cw-lamp { position:absolute; left:500px; top:-300px; width:1100px; height:1100px; border-radius:50%; background:radial-gradient(circle,rgba(255,214,150,.55),transparent 65%); }
.poster { position:absolute; padding:16px; background:#161616; box-shadow:0 26px 40px rgba(40,25,0,.32); opacity:0; }
.poster .art { position:relative; width:100%; height:100%; border:13px solid #fbfaf7; display:flex; align-items:center; justify-content:center; overflow:hidden; }
.poster .art::after { content:""; position:absolute; inset:0; background:linear-gradient(125deg,rgba(255,255,255,.38) 0 22%,transparent 22% 100%); }
.poster .art i { position:absolute; border-radius:50%; background:rgba(255,255,255,.22); }
.poster svg { position:relative; width:120px; height:120px; filter:drop-shadow(0 4px 8px rgba(0,0,0,.2)); }
.cw-sofa { position:absolute; left:-80px; top:1430px; width:1240px; height:600px; border-radius:180px 180px 0 0; background:linear-gradient(180deg,#6d8197,#4a5b70); box-shadow:inset 0 14px 0 rgba(255,255,255,.12); }
.cw-sofa i { position:absolute; top:40px; width:6px; height:300px; background:rgba(0,0,0,.16); border-radius:3px; }

/* ui world */
.ui-bg { background:#f3f4f7; }
.uibar { position:absolute; left:0; top:0; width:1080px; height:120px; padding-left:190px; display:flex; align-items:center; gap:14px; font-weight:800; font-size:34px; color:#222; border-bottom:2px solid #e3e5ea; background:#fafbfc; opacity:0; }
.uibar .spark { color:#f26b3a; font-size:42px; }
.uibar .dots { margin-left:auto; margin-right:44px; color:#c8ccd3; font-size:22px; letter-spacing:6px; }
.uiside { position:absolute; left:0; top:120px; width:130px; height:1800px; border-right:2px solid #e3e5ea; padding-top:44px; display:flex; flex-direction:column; align-items:center; gap:30px; opacity:0; }
.uiside i { width:54px; height:54px; border-radius:14px; border:3px solid #d4d8df; background:#fff; }
.uiside i.on { background:#dce7ff; border-color:#2f6bff; }
.drop { position:absolute; left:200px; top:1110px; width:800px; height:180px; border:4px dashed #8fb0ff; border-radius:30px; background:#eef3ff; display:flex; align-items:center; justify-content:center; opacity:0; }
.chip { padding:16px 30px; border-radius:20px; background:#fff; font-weight:700; font-size:34px; box-shadow:0 6px 16px rgba(0,0,0,.08); }
.chip b { color:#fff; background:#22c55e; border-radius:50%; padding:0 10px; margin-left:8px; font-size:26px; }
.prompt { position:absolute; left:200px; top:1320px; width:800px; height:130px; border-radius:28px; background:#fff; box-shadow:0 8px 24px rgba(0,0,0,.08); display:flex; align-items:center; padding-left:40px; font-size:42px; font-weight:600; opacity:0; }
.caret { width:4px; height:48px; background:#2f6bff; margin-left:4px; }
.send { position:absolute; right:22px; top:22px; width:86px; height:86px; border-radius:50%; background:#2f6bff; display:flex; align-items:center; justify-content:center; }
.send svg { width:48px; }
.ripple { position:absolute; left:899px; top:1342px; width:86px; height:86px; border-radius:50%; border:5px solid #2f6bff; opacity:0; }
.done { position:absolute; left:200px; top:1490px; display:flex; gap:16px; flex-wrap:wrap; width:800px; }
.done span { padding:14px 26px; border-radius:999px; background:#dcfce7; color:#15803d; font-weight:800; font-size:32px; opacity:0; }
.thumb { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:hidden; transform-origin:0 0; z-index:5; }
.cursor { position:absolute; left:0; top:0; width:64px; z-index:20; filter:drop-shadow(0 4px 6px rgba(0,0,0,.3)); opacity:0; }

/* frame break */
.fb-rect { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:visible; z-index:6; filter:drop-shadow(0 24px 30px rgba(0,0,0,.22)); }
.fb-rect rect { fill:none; stroke:#fff; stroke-width:16; }
.fb-cut { position:absolute; left:0; top:0; width:1080px; height:1920px; z-index:7; }
.shards { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:visible; z-index:8; }
.shards polygon { fill:#fff; stroke:#d7dbe3; stroke-width:2; opacity:0; }

/* digital zoom */
.zw { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.rec { position:absolute; left:48px; top:130px; color:#fff; font:700 32px "JetBrains Mono"; display:flex; align-items:center; gap:14px; text-shadow:0 2px 6px rgba(0,0,0,.45); }
.rec i { width:24px; height:24px; border-radius:50%; background:#ff3b30; }
.tc { position:absolute; right:52px; top:134px; color:#fff; font:700 30px "JetBrains Mono"; text-shadow:0 2px 6px rgba(0,0,0,.45); }
.brk { position:absolute; width:110px; height:110px; border:8px solid #fff; filter:drop-shadow(0 2px 4px rgba(0,0,0,.4)); }
.brk.tl { left:44px; top:210px; border-right:0; border-bottom:0; } .brk.tr { right:44px; top:210px; border-left:0; border-bottom:0; }
.brk.bl { left:44px; bottom:60px; border-right:0; border-top:0; } .brk.br { right:44px; bottom:60px; border-left:0; border-top:0; }
.thirds { position:absolute; left:0; top:0; width:1080px; height:1920px; background:
  linear-gradient(90deg,transparent 359px,rgba(255,255,255,.22) 359px 361px,transparent 361px 719px,rgba(255,255,255,.22) 719px 721px,transparent 721px),
  linear-gradient(transparent 639px,rgba(255,255,255,.22) 639px 641px,transparent 641px 1279px,rgba(255,255,255,.22) 1279px 1281px,transparent 1281px); }
.ret { position:absolute; width:280px; height:280px; opacity:0; }
.ret i { position:absolute; width:56px; height:56px; border:6px solid #ffd23f; }
.ret i:nth-child(1){left:0;top:0;border-right:0;border-bottom:0} .ret i:nth-child(2){right:0;top:0;border-left:0;border-bottom:0}
.ret i:nth-child(3){left:0;bottom:0;border-right:0;border-top:0} .ret i:nth-child(4){right:0;bottom:0;border-left:0;border-top:0}
.zread { position:absolute; right:86px; bottom:100px; color:#fff; font:700 80px "JetBrains Mono"; text-shadow:0 3px 12px rgba(0,0,0,.45); }
.zbar { position:absolute; left:290px; bottom:110px; width:420px; height:8px; border-radius:4px; background:rgba(255,255,255,.35); }
.zbar i { position:absolute; left:0; top:-10px; width:28px; height:28px; border-radius:50%; background:#fff; }

/* phone */
.ph-bg { background:radial-gradient(circle at 50% 30%,#f7f9ff,#d6e2ff); }
.phone { position:absolute; left:225px; top:330px; width:630px; height:1150px; z-index:5; }
.bezel { position:absolute; inset:0; border-radius:96px; background:#0e0e10; box-shadow:0 60px 100px rgba(20,40,110,.38),inset 0 0 0 5px #3a3a40; opacity:0; }
.screen { position:absolute; left:20px; top:20px; width:590px; height:1110px; border-radius:76px; overflow:hidden; background:#000; }
.screen video { left:0 !important; top:0 !important; width:100% !important; height:100% !important; }
.island { position:absolute; left:220px; top:22px; width:150px; height:44px; border-radius:24px; background:#000; opacity:0; }
.rail { position:absolute; right:16px; top:560px; display:flex; flex-direction:column; gap:36px; align-items:center; opacity:0; }
.rail div { display:flex; flex-direction:column; align-items:center; color:#fff; font-weight:800; font-size:24px; text-shadow:0 1px 4px rgba(0,0,0,.6); }
.rail svg { width:72px; height:72px; filter:drop-shadow(0 2px 4px rgba(0,0,0,.4)); }
.rail div:first-child path { fill:#ff3d6e; }
.handle { position:absolute; left:28px; bottom:54px; width:470px; color:#fff; font-size:28px; line-height:1.45; text-shadow:0 1px 5px rgba(0,0,0,.7); opacity:0; }
.handle span { font-size:24px; opacity:.92; }
.prog { position:absolute; left:0; bottom:0; width:590px; height:7px; background:rgba(255,255,255,.25); }
.prog i { display:block; width:100%; height:100%; background:#fff; transform-origin:0 50%; }
.bigheart { position:absolute; left:175px; top:430px; width:240px; height:240px; opacity:0; }
.bigheart path { fill:#ff3d6e; }
.fheart { position:absolute; left:760px; top:1000px; width:78px; height:78px; opacity:0; z-index:9; }
.fheart path { fill:#ff3d6e; }

/* checklist */
.glass { position:absolute; left:60px; width:960px; padding:40px 44px 44px; border-radius:42px; background:rgba(24,25,29,.74); backdrop-filter:blur(26px);
  box-shadow:0 30px 70px rgba(0,0,0,.32),inset 0 0 0 2px rgba(255,255,255,.14); color:#fff; opacity:0; }
.ghead { display:flex; justify-content:space-between; font:700 26px "JetBrains Mono"; letter-spacing:.08em; color:rgba(255,255,255,.62); margin-bottom:18px; }
.gi { position:relative; display:flex; align-items:center; gap:26px; height:92px; font-size:48px; font-weight:700; }
.ck { position:relative; width:54px; height:54px; border-radius:50%; border:4px solid rgba(255,255,255,.45); display:flex; align-items:center; justify-content:center; flex:none; }
.ck svg { width:38px; } .ck path { fill:none; stroke:#fff; stroke-width:3.6; stroke-linecap:round; stroke-linejoin:round; stroke-dasharray:1; stroke-dashoffset:1; }
.ck em { position:absolute; inset:-4px; border-radius:50%; border:4px solid #22c55e; opacity:0; }
.gi u { position:absolute; left:80px; top:46px; height:5px; background:#fff; transform-origin:0 50%; }
.gbar { height:10px; border-radius:5px; background:rgba(255,255,255,.15); margin-top:22px; overflow:hidden; }
.gbar i { display:block; height:100%; background:linear-gradient(90deg,#22c55e,#7ee8a2); transform-origin:0 50%; }

/* headline wall */
.cork { background:radial-gradient(circle at 30% 20%,#f0e9db,#d9cdb6); }
.clipping { position:absolute; padding:34px 30px 26px; background:linear-gradient(180deg,#fdfbf4,#f4efe2); box-shadow:0 20px 34px rgba(60,40,10,.28); opacity:0; z-index:2;
  clip-path:polygon(0 0,100% 0,100% 94%,94% 100%,86% 95%,77% 100%,66% 96%,55% 100%,44% 95%,33% 100%,22% 96%,11% 100%,0 95%); }
.clipping h3 { font-family:"Playfair Display",serif; font-weight:900; font-size:56px; line-height:1.0; letter-spacing:-.01em; color:#141414; }
.clipping p { font-family:"EB Garamond",serif; font-size:30px; font-style:italic; color:#555; margin:12px 0 14px; }
.clipping span { display:block; height:9px; background:#ddd6c8; margin-top:10px; width:92%; }
.clipping span + span { width:68%; }
.pin { position:absolute; left:50%; top:10px; width:34px; height:34px; margin-left:-17px; border-radius:50%; background:radial-gradient(circle at 35% 35%,#ff7a6b,#c81e1e); box-shadow:0 4px 7px rgba(0,0,0,.35); }
.ctape { position:absolute; left:50%; top:-6px; width:160px; height:50px; margin-left:-80px; background:rgba(255,238,160,.8); transform:rotate(-4deg); }

/* zoom-through */
.speed { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:visible; opacity:0; }
.speed line { stroke:rgba(255,255,255,.85); stroke-width:6; stroke-linecap:round; }
.flash { position:absolute; left:0; top:0; width:1080px; height:1920px; background:#fff; opacity:0; z-index:12; }
.cutw2 { position:absolute; left:0; top:760px; width:1080px; text-align:center; font-size:290px; font-weight:800; color:#2f6bff; letter-spacing:-.03em; opacity:0; z-index:11;
  text-shadow:-10px 0 0 rgba(255,60,120,.55),10px 0 0 rgba(0,220,255,.55),0 14px 60px rgba(255,255,255,.7); }

/* chart */
.stat { position:absolute; left:60px; top:1190px; width:960px; height:600px; padding:44px 50px; border-radius:40px; background:#fff; box-shadow:0 30px 70px rgba(0,0,0,.25); opacity:0; }
.slab { font-size:34px; font-weight:700; color:#8a8f98; }
.snum { font-size:140px; font-weight:800; letter-spacing:-.04em; line-height:1.0; margin-top:4px; }
.sdelta { position:absolute; right:50px; top:56px; padding:12px 24px; border-radius:999px; background:#dcfce7; color:#15803d; font-weight:800; font-size:34px; opacity:0; }
.chart { position:absolute; left:50px; bottom:40px; width:860px; height:270px; overflow:visible; }
.chart .gl { stroke:#eef0f4; stroke-width:2; }
.chart .bar { fill:#d5e1ff; }
.chart .ln { fill:none; stroke:#2f6bff; stroke-width:8; stroke-linecap:round; stroke-dasharray:1; stroke-dashoffset:1; }
.chart .dt { fill:#2f6bff; stroke:#fff; stroke-width:6; }
.chart .pulse { fill:none; stroke:#2f6bff; stroke-width:4; opacity:0; }

/* pull-back */
.ed-bg { background:#0f1014; }
.edbar { position:absolute; left:0; top:0; width:1080px; height:100px; display:flex; align-items:center; gap:14px; padding-left:180px; color:#e8e9ee; font-size:32px; border-bottom:2px solid #24262d; opacity:0; }
.edbar i { width:20px; height:20px; border-radius:50%; } .edbar b { margin-left:18px; }
.edbar span { margin-left:auto; margin-right:40px; font:500 24px "JetBrains Mono"; color:#7d818c; }
.pb { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:hidden; transform-origin:0 0; z-index:3; }
.rend { position:absolute; left:640px; top:176px; padding:12px 20px; border-radius:14px; background:rgba(20,20,24,.86); color:#fff; font:700 26px "JetBrains Mono"; z-index:4; opacity:0; }
.tlp { position:absolute; left:34px; top:1190px; width:1012px; height:640px; border-radius:30px; background:#1a1b21; padding:70px 36px 30px; opacity:0; }
.ruler { position:absolute; left:206px; top:26px; width:770px; height:24px; background:repeating-linear-gradient(90deg,#4a4d57 0 2px,transparent 2px 38px); }
.trow { position:relative; height:160px; display:flex; align-items:center; color:#9a9eaa; font-size:30px; font-weight:700; }
.trow > span { width:170px; flex:none; }
.track { position:relative; height:110px; width:770px; display:flex; gap:8px; transform-origin:0 50%; }
.track .tile { flex:1; border-radius:14px; background:linear-gradient(135deg,#3b74ff,#7aa2ff); position:relative; }
.track .tile::after { content:""; position:absolute; left:50%; top:50%; margin:-14px 0 0 -10px; border-left:22px solid rgba(255,255,255,.85); border-top:14px solid transparent; border-bottom:14px solid transparent; }
.track .cap { border-radius:14px; background:#f5a524; padding:22px 18px; }
.track .cap i { display:block; height:10px; border-radius:5px; background:rgba(255,255,255,.7); margin-bottom:12px; }
.wave { width:770px; height:110px; border-radius:14px; background:#173d27; }
.wave rect { fill:#22c55e; }
.phd { position:absolute; left:242px; top:60px; width:5px; height:540px; background:#ff3b30; z-index:3; }
.phd::before { content:""; position:absolute; left:-12px; top:-8px; width:29px; height:20px; background:#ff3b30; border-radius:5px; }

/* green screen */
.green { background:#14b04a; }
.gs-layer { clip-path:inset(0% 0% 100% 0%); }
.space { background:radial-gradient(circle at 50% 30%,#3b1a86,#120836 60%,#07041a); }
.nebula { position:absolute; border-radius:50%; filter:blur(90px); opacity:.7; }
.sunset { background:linear-gradient(180deg,#2b1a6e 0%,#8a3cc8 30%,#ff5e7e 58%,#ffb36b 74%,#1d2a6b 74.2%,#0e1640 100%); }
.sun { position:absolute; left:290px; top:860px; width:500px; height:500px; border-radius:50%; background:linear-gradient(180deg,#ffe27a,#ff7a59);
  -webkit-mask:linear-gradient(180deg,#000 0 52%,transparent 52% 56%,#000 56% 64%,transparent 64% 68%,#000 68% 76%,transparent 76% 81%,#000 81% 88%,transparent 88%); }
.gs-edge { position:absolute; left:0; top:0; width:1080px; height:10px; background:#fff; box-shadow:0 0 30px 10px rgba(160,200,255,.9); opacity:0; z-index:4; }
.shark { position:absolute; left:0; top:0; width:320px; opacity:0; }
.kchip { position:absolute; left:50%; top:40px; margin-left:-230px; width:460px; z-index:61; display:flex; align-items:center; justify-content:center; gap:14px; padding:14px 0; border-radius:999px; background:rgba(255,255,255,.94); font:700 28px "JetBrains Mono"; opacity:0; }
.kchip i { width:22px; height:22px; border-radius:50%; background:#14b04a; }

/* paper cut / doodle */
.kraft { background:#d8bf8c; }
.sheet { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:visible; }
.tape { position:absolute; width:250px; height:70px; background:rgba(255,238,160,.75); box-shadow:0 3px 8px rgba(0,0,0,.12); z-index:6; }
.stk { position:absolute; left:0; top:0; width:1080px; height:1920px; filter:drop-shadow(0 24px 26px rgba(40,20,0,.30)); opacity:0; z-index:4; }
.doodles { position:absolute; left:0; top:0; width:1080px; height:1920px; z-index:6; overflow:visible; }
.doodles path { fill:none; stroke-width:11; stroke-linecap:round; stroke-linejoin:round; stroke-dasharray:1; stroke-dashoffset:1; }
.hand { font-family:"Instrument Serif"; font-style:italic; font-size:150px; fill:#ffd23f; opacity:0; }

/* vertigo */
.vt-bg { background:radial-gradient(circle at 50% 35%,#f8faff,#dfe7fb); }
.tun { position:absolute; left:0; top:0; width:1080px; height:1920px; }
.tun rect, .tun line { fill:none; stroke-width:5; }
.dz { position:absolute; left:0; top:0; width:1080px; height:1920px; transform-origin:50% 100%; filter:drop-shadow(0 30px 34px rgba(20,40,110,.28)); }

/* cover story */
.cream { background:#f2ecdf; }
.mast { position:absolute; left:0; top:34px; width:1080px; text-align:center; font-family:"Playfair Display",serif; font-weight:900; line-height:1; letter-spacing:-.02em; color:#d3202f; white-space:nowrap; }
.mast span { display:inline-block; opacity:0; }
.issue { position:absolute; left:44px; right:44px; top:44px; display:flex; justify-content:space-between; font:700 25px "JetBrains Mono"; z-index:61; color:#111; }
.issue b { margin-left:auto; }
.big17 { position:absolute; left:40px; top:740px; font-family:"Playfair Display",serif; font-weight:900; font-size:240px; line-height:1; color:#d3202f; z-index:6; opacity:0; }
.cl { position:absolute; left:46px; top:1000px; font-family:"Playfair Display",serif; font-weight:900; font-size:76px; line-height:1.05; color:#fff; text-shadow:0 3px 18px rgba(0,0,0,.55); z-index:6; }
.cl span { display:inline-block; opacity:0; }
.qt { position:absolute; left:46px; top:1220px; font-family:"EB Garamond",serif; font-style:italic; font-size:48px; line-height:1.15; color:#fff; text-shadow:0 2px 14px rgba(0,0,0,.6); z-index:6; opacity:0; }
.band { position:absolute; left:0; top:1640px; width:1080px; height:140px; background:#111; color:#fff; font-weight:800; font-size:40px; letter-spacing:.12em; display:flex; align-items:center; padding-left:46px; z-index:6; opacity:0; }
.bc { position:absolute; right:40px; top:22px; width:170px; height:96px; background:repeating-linear-gradient(90deg,#fff 0 4px,transparent 4px 7px,#fff 7px 9px,transparent 9px 15px); }
.sheen { position:absolute; left:-700px; top:0; width:500px; height:1920px; background:linear-gradient(100deg,transparent,rgba(255,255,255,.45),transparent); z-index:9; transform:skewX(-14deg); }

/* glass type */
.glassbg { background:linear-gradient(160deg,#2948ff,#7a3cff 52%,#ff6ec7); }
.blob { position:absolute; width:700px; height:700px; border-radius:50%; filter:blur(100px); opacity:.75; }
.gpanel { position:absolute; left:70px; top:70px; width:940px; height:700px; border-radius:70px; background:rgba(255,255,255,.12); overflow:hidden;
  box-shadow:inset 0 0 0 3px rgba(255,255,255,.55),0 40px 80px rgba(40,0,120,.25); backdrop-filter:blur(14px); opacity:0; }
.gpanel i { position:absolute; left:-500px; top:-100px; width:260px; height:1000px; background:linear-gradient(90deg,transparent,rgba(255,255,255,.4),transparent); transform:rotate(18deg); }
.gtype { position:absolute; left:0; width:1080px; text-align:center; font-weight:800; letter-spacing:-.03em; line-height:1; white-space:nowrap;
  color:rgba(255,255,255,.18); -webkit-text-stroke:5px rgba(255,255,255,.94); text-shadow:0 18px 60px rgba(40,0,120,.35); opacity:0; }
.gchip { position:absolute; padding:20px 36px; border-radius:999px; background:rgba(255,255,255,.2); backdrop-filter:blur(16px); box-shadow:inset 0 0 0 2.5px rgba(255,255,255,.6),0 16px 30px rgba(40,0,120,.25);
  color:#fff; font-weight:800; font-size:42px; z-index:8; opacity:0; white-space:nowrap; }
"""


# ----------------------------------------------------------------------------------------- effects
def _orbit_html(c):
    i, p = c.id, c.p
    cx, cy, rx, ry = p['_ring']
    ring = lambda part: (f'<g transform="rotate(-9 {cx} {cy})" clip-path="url(#{i}-{part})"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" class="dash"/></g>')
    o = ''
    if c.reel:
        o += '<div class="fxpage"></div>'
    o += (f'<svg class="ring" id="{i}-rb" viewBox="0 0 1080 1920" style="z-index:1;opacity:0"><defs>'
          f'<clipPath id="{i}-up"><rect x="-400" y="-400" width="1880" height="{cy + 400}"/></clipPath>'
          f'<clipPath id="{i}-lo"><rect x="-400" y="{cy}" width="1880" height="1400"/></clipPath></defs>{ring("up")}</svg>')
    for k, ic in enumerate(p['icons'][:6]):
        bg = ICON_BG.get(ic, '#2f6bff')
        glow = '#2f6bff' if ic == 'play' else ('#f26b3a' if ic == 'burst' else '#ff3d6e' if ic == 'heart' else '#7a3cff')
        o += f'<div class="orb" id="{i}-o{k}" style="background:{bg};box-shadow:0 20px 40px rgba(20,30,60,.25),0 0 46px {glow}55">{ICON.get(ic, ICON["star"])}</div>'
    o += f'<div class="frame" id="{i}-f">{c.vid("m")}{c.badge}</div>'
    o += f'<svg class="ring" id="{i}-rf" viewBox="0 0 1080 1920" style="z-index:8;opacity:0">{ring("lo")}</svg>'
    return o


_orbit_js = r"""
const [cx, cy, rx, ry] = p._ring, ph = -9 * Math.PI / 180, n = p.icons.length;
gsap.set(q('-f'), { transformPerspective: 2600 });
if (reel) {
  tl.fromTo(q('-f'), { scale: 1, rotationY: 0, rotationX: 0, rotation: 0 }, { scale: .74, rotationY: -18, rotationX: 6, rotation: 2.5, duration: .6, ease: 'power3.inOut', immediateRender: false }, S + .05);
  tl.to(q('-f'), { rotationY: -8, rotationX: 3, rotation: 1.2, duration: Math.max(.1, D - 1.2), ease: 'sine.inOut' }, S + .65);
  tl.to(q('-f'), { scale: 1, rotationY: 0, rotationX: 0, rotation: 0, duration: .5, ease: 'power3.inOut' }, S + D - .55);
  tl.fromTo(q('-f'), { borderRadius: 0 }, { borderRadius: 60, duration: .4, immediateRender: false }, S + .1);
  tl.to(q('-f'), { borderRadius: 0, duration: .3 }, S + D - .35);
} else tl.fromTo(q('-f'), { rotationY: -24, rotationX: 7, rotation: 3 }, { rotationY: -7, rotationX: 3, rotation: 1.5, duration: D, ease: 'sine.inOut', immediateRender: false }, S);
tl.fromTo(q('-rb') + ',' + q('-rf'), { opacity: 0 }, { opacity: 1, duration: .45, immediateRender: false }, S + .3);
if (reel) tl.to(q('-rb') + ',' + q('-rf'), { opacity: 0, duration: .3 }, S + D - .6);
tl.fromTo(q('-rb') + ' .dash,' + q('-rf') + ' .dash', { strokeDashoffset: 0 }, { strokeDashoffset: -320, duration: D, ease: 'none', immediateRender: false }, S);
const orbs = [...Array(n).keys()].map(k => document.querySelector(q('-o' + k)));
P(pp => { const t = pp * D; orbs.forEach((el, k) => {
  const th = k * 2 * Math.PI / n + t * (p.speed || 1.5) + .5, ex = rx * Math.cos(th), ey = ry * Math.sin(th);
  const x = cx + ex * Math.cos(ph) - ey * Math.sin(ph), y = cy + ex * Math.sin(ph) + ey * Math.cos(ph), front = Math.sin(th) > 0;
  let o = Math.max(0, Math.min(1, (t - .35 - k * .12) * 5)); if (reel) o = Math.min(o, Math.max(0, (D - .5 - t) * 5));
  gsap.set(el, { x: x - 75, y: y - 75, scale: (front ? 1.1 : .78) * (.6 + .4 * o), zIndex: front ? 9 : 2, opacity: o }); }); }, S, D);
"""


def _orbit_defaults(D, reel):
    return {'icons': ['play', 'burst', 'heart', 'note'], 'speed': 1.5,
            '_ring': [540, 960, 600, 180] if reel else [540, 1010, 720, 215]}


def _couch_html(c):
    i, p = c.id, c.p
    o = f'<div class="frame" id="{i}-f"><div class="fill cw-wall"></div><div class="cw-lamp"></div>'
    for k, (x, y, w, hh, bg, ic) in enumerate(p['posters'][:5]):
        o += (f'<div class="poster" id="{i}-p{k}" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px">'
              f'<div class="art" style="background:{bg}"><i style="left:-30%;top:55%;width:90%;height:90%"></i>'
              f'<i style="left:60%;top:-30%;width:60%;height:60%"></i>{ICON.get(ic, "")}</div></div>')
    o += (f'<div class="cw-sofa" id="{i}-sofa"><i style="left:400px"></i><i style="left:830px"></i></div>'
          f'{c.vid("m")}<div class="vig" id="{i}-vg"></div><div class="cutw">{c.vid("w")}</div>{c.badge}</div>')
    return o


_couch_js = r"""
tl.to(q('-m'), { opacity: 0, duration: .35 }, S + .3);
tl.to(q('-vg'), { opacity: 1, duration: .35 }, S + .3);
tl.from(q('-sofa'), { y: 500, duration: .55, ease: 'power3.out', immediateRender: false }, S + .3);
const ps = document.querySelectorAll(q('-f') + ' .poster');
ps.forEach((el, k) => { const r = [-3, 4, 3, -4, 2][k % 5];
  tl.fromTo(el, { y: -300, rotation: r * 6, opacity: 0 }, { y: 0, rotation: r, opacity: 1, duration: .55, ease: 'back.out(1.5)', immediateRender: false }, S + .38 + k * .1);
  tl.fromTo(el, { rotation: r + 4 }, { rotation: r, duration: .9, ease: 'elastic.out(1,.35)', immediateRender: false }, S + .93 + k * .1); });
"""


def _couch_defaults(D, reel):
    return {'posters': [(48, 250, 330, 440, 'linear-gradient(140deg,#3f7bff,#8fb3ff)', 'play'),
                        (712, 210, 316, 420, 'linear-gradient(140deg,#21a86b,#8fe8b5)', 'burst'),
                        (66, 880, 290, 380, 'linear-gradient(140deg,#ff5a36,#ffc07a)', 'heart'),
                        (740, 840, 290, 380, 'linear-gradient(140deg,#6d4dff,#d0a8ff)', 'star')]}


def _ui_html(c):
    i, p = c.id, c.p
    chips = ''.join(f'<span>{esc(t)}</span>' for t in p['chips'])
    return (f'<div class="frame ui-bg" id="{i}-f"><div class="uibar"><span class="spark">✳</span>{esc(p["app"])}<span class="dots">● ● ●</span></div>'
            '<div class="uiside">' + ''.join(f'<i class="{"on" if j == 1 else ""}"></i>' for j in range(5)) + '</div>'
            f'<div class="drop" id="{i}-drop"><div class="chip" id="{i}-chip">🎬 {esc(p["file"])} <b>✓</b></div></div>'
            f'<div class="prompt" id="{i}-pr"><span id="{i}-ty"></span><span class="caret"></span>'
            '<div class="send" id="' + i + '-send"><svg viewBox="0 0 40 40"><path d="M11 20 H28 M21 13 L28 20 L21 27" stroke="#fff" stroke-width="3.6" fill="none" stroke-linecap="round"/></svg></div></div>'
            f'<div class="ripple" id="{i}-rp"></div><div class="done" id="{i}-done">{chips}</div>'
            f'<div class="thumb" id="{i}-th">{c.vid("m")}</div>'
            f'<svg class="cursor" id="{i}-cur" viewBox="0 0 24 30"><path d="M2 2 L2 24 L8 18 L12 28 L16 26 L12 16 L20 16Z" fill="#fff" stroke="#111" stroke-width="2"/></svg>{c.badge}</div>')


_ui_js = r"""
const ui = q('-f') + ' .uibar,' + q('-f') + ' .uiside,' + q('-drop') + ',' + q('-pr');
tl.to(q('-th'), { x: 286, y: 150, scale: .47, borderRadius: 54, boxShadow: '0 24px 50px rgba(0,0,0,.2)', duration: .6, ease: 'power3.inOut' }, S + .12);
tl.fromTo(ui, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .35, stagger: .05, immediateRender: false }, S + .35);
tl.fromTo(q('-chip'), { scale: .5, opacity: 0 }, { scale: 1, opacity: 1, duration: .3, ease: 'back.out(2.4)', immediateRender: false }, S + p.chip);
const tx = p.prompt; P(pp => { document.querySelector(q('-ty')).textContent = tx.slice(0, Math.round(pp * tx.length)); }, S + p.type0, Math.max(.2, p.type1 - p.type0));
tl.fromTo(q('-cur'), { x: 980, y: 1820, opacity: 0 }, { x: 930, y: 1390, opacity: 1, duration: .5, ease: 'power2.inOut', immediateRender: false }, S + p.send - .55);
tl.to(q('-send'), { scale: .8, duration: .08, yoyo: true, repeat: 1 }, S + p.send);
tl.fromTo(q('-rp'), { scale: .6, opacity: .9 }, { scale: 2.2, opacity: 0, duration: .45, ease: 'power2.out', immediateRender: false }, S + p.send);
tl.fromTo(q('-done') + ' span', { y: 30, opacity: 0 }, { y: 0, opacity: 1, stagger: .12, duration: .28, ease: 'back.out(2)', immediateRender: false }, S + p.done);
tl.to(q('-th'), { boxShadow: '0 0 0 10px #2f6bff, 0 24px 50px rgba(47,107,255,.4)', duration: .2 }, S + p.done + .3);
tl.to(q('-th'), { scale: .5, duration: .14, yoyo: true, repeat: 1, ease: 'power2.out' }, S + p.done + .3);
if (reel) { tl.to(q('-th'), { x: 0, y: 0, scale: 1, borderRadius: 0, boxShadow: '0 0 0 0 rgba(0,0,0,0)', duration: .45, ease: 'power3.inOut' }, S + D - .5);
  tl.to(q('-cur'), { opacity: 0, duration: .2 }, S + D - .5); }
"""


def _ui_defaults(D, reel):
    return {'app': 'Trợ lý dựng video', 'file': 'clip_001.mp4', 'prompt': 'make it pop', 'chips': ['✓ Phụ đề', '✓ Nhạc', '✓ Zoom'],
            'chip': round(D * .24, 2), 'type0': round(D * .3, 2), 'type1': round(D * .52, 2), 'send': round(D * .57, 2), 'done': round(D * .62, 2)}


def _fb_html(c):
    i, p = c.id, c.p
    t, s, b = p['inset']
    hx = c.h['x']
    rnd = random.Random(4)
    shards = ''
    for k in range(7):
        x = clamp(hx + rnd.uniform(-170, 170), s + 20, 1080 - s - 20); y = t + rnd.uniform(-6, 6); r = rnd.uniform(12, 26)
        pts = ' '.join(f'{x + r * math.cos(a):.0f},{y + r * math.sin(a):.0f}' for a in (rnd.uniform(0, 2), rnd.uniform(2, 4), rnd.uniform(4, 6)))
        shards += f'<polygon points="{pts}"/>'
    badge = c.badge.replace('class="badge', f'style="left:{s + 48}px;top:{t + 48}px" class="badge') if c.badge else ''
    o = '<div class="fxpage"></div>' if c.reel else ''
    o += (f'<div class="frame" id="{i}-f" style="clip-path:inset(0px 0px 0px 0px round {p["_fr"]}px)">{c.vid("m")}</div>'
          f'<svg class="fb-rect" viewBox="0 0 1080 1920"><rect id="{i}-r" x="0" y="0" width="1080" height="1920" rx="44" opacity="0"/></svg>'
          f'<div class="fb-cut" id="{i}-c">{c.vid("w", style=f"clip-path:inset(-900px -900px {b}px -900px)")}</div>'
          f'<svg class="shards" id="{i}-sh" viewBox="0 0 1080 1920">{shards}</svg>'
          f'<div style="position:absolute;inset:0;z-index:9">{badge}</div>')
    return o


_fb_js = r"""
const [t, s, b] = p.inset, R = 44, a = p.at;
tl.fromTo(q(''), { scale: 1 }, { scale: reel ? 1 : 1.04, duration: D, ease: 'none', immediateRender: false }, S);
tl.fromTo(q('-f'), { clipPath: `inset(0px 0px 0px 0px round ${p._fr}px)` }, { clipPath: `inset(${t}px ${s}px ${b}px ${s}px round ${R}px)`, duration: .6, ease: 'power3.inOut', immediateRender: false }, S + a);
tl.to(q('-r'), { attr: { x: s, y: t, width: 1080 - 2 * s, height: 1920 - t - b }, opacity: 1, duration: .6, ease: 'power3.inOut' }, S + a);
const sh = document.querySelectorAll(q('-sh') + ' polygon');
sh.forEach((el, k) => { const dx = (k - 3) * 38, dy = -120 - (k % 3) * 70;
  tl.fromTo(el, { x: 0, y: 0, rotation: 0, opacity: 0, transformOrigin: '50% 50%' }, { x: dx, y: dy, rotation: (k % 2 ? 1 : -1) * 160, opacity: 1, duration: .5, ease: 'power2.out', immediateRender: false }, S + a + .42);
  tl.to(el, { opacity: 0, duration: .3 }, S + a + .8); });
if (reel) { tl.fromTo(q('-f'), { clipPath: `inset(${t}px ${s}px ${b}px ${s}px round ${R}px)` }, { clipPath: 'inset(0px 0px 0px 0px round 0px)', duration: .45, ease: 'power3.inOut', immediateRender: false }, S + D - .5);
  tl.to(q('-r'), { attr: { x: 0, y: 0, width: 1080, height: 1920 }, opacity: 0, duration: .45, ease: 'power3.inOut' }, S + D - .5); }
"""


def _fb_defaults(D, reel):
    return {'at': .45, 'inset': [470, 140, 110], '_fr': 0 if reel else 64}


def _dz_html(c):
    i = c.id
    hx, ht = c.h['x'], c.h['top']
    return (f'<div class="frame" id="{i}-f"><div class="zw" id="{i}-z" style="transform-origin:{hx}px {ht + 230}px">{c.vid("m")}</div>'
            f'<div class="thirds"></div><div class="rec"><i id="{i}-dot"></i>REC</div><div class="tc" id="{i}-tc">00:00:00:00</div>'
            '<div class="brk tl"></div><div class="brk tr"></div><div class="brk bl"></div><div class="brk br"></div>'
            f'<div class="ret" id="{i}-ret" style="left:{hx - 140}px;top:{ht + 90}px"><i></i><i></i><i></i><i></i></div>'
            f'<div class="zbar"><i id="{i}-zk"></i></div><div class="zread" id="{i}-zr">1.0×</div>{c.badge}</div>')


_dz_js = r"""
P(pp => { const t = pp * D; document.querySelector(q('-dot')).style.opacity = Math.floor(t * 2) % 2 ? .2 : 1;
  const f = Math.floor(t * 30); document.querySelector(q('-tc')).textContent = '00:00:' + String(Math.floor(f / 30)).padStart(2, '0') + ':' + String(f % 30).padStart(2, '0'); }, S, D);
const list = [[0, '1.0×']];
p.zooms.forEach(z => { const t = z.at;
  tl.fromTo(q('-ret'), { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: .35, ease: 'power3.out', immediateRender: false }, S + t - .45);
  tl.to(q('-ret'), { opacity: 0, duration: .08 }, S + t);
  tl.to(q('-z'), { scale: z.z, duration: .24, ease: 'power4.out' }, S + t);
  tl.to(q('-z'), { filter: 'blur(10px)', duration: .08, yoyo: true, repeat: 1 }, S + t);
  tl.to(q('-zk'), { x: 392 * (z.z - 1) / 2, duration: .24, ease: 'power4.out' }, S + t);
  list.push([t, z.z.toFixed(1) + '×']); });
texts(document.querySelector(q('-zr')), S, D, list);
if (reel) { tl.to(q('-z'), { scale: 1, duration: .25, ease: 'power3.inOut' }, S + D - .3); }
"""


def _dz_defaults(D, reel):
    return {'zooms': [{'at': round(D * .35, 2), 'z': 1.5}, {'at': round(D * .68, 2), 'z': 2.3}]}


def _phone_html(c):
    i, p = c.id, c.p
    return (f'<div class="frame ph-bg" id="{i}-f"><div class="phone" id="{i}-ph"><div class="bezel" id="{i}-bz"></div><div class="screen">'
            f'{c.vid("m")}<div class="island" id="{i}-is"></div><div class="rail" id="{i}-rl">'
            f'<div>{ICON["heart"]}<b>{esc(p["likes"])}</b></div><div>{ICON["chat"]}<b>{esc(p["comments"])}</b></div><div>{ICON["play"]}<b>Share</b></div></div>'
            f'<div class="handle" id="{i}-hd"><b>{esc(p["handle"])}</b> · Follow<br><span>{esc(p["caption"])}</span></div>'
            f'<div class="bigheart" id="{i}-bh">{ICON["heart"]}</div><div class="prog"><i id="{i}-pg"></i></div></div></div>'
            + ''.join(f'<div class="fheart" id="{i}-fh{j}">{ICON["heart"]}</div>' for j in range(6)) + f'{c.badge}</div>')


_phone_js = r"""
gsap.set(q('-ph'), { transformPerspective: 2200 });
tl.fromTo(q('-ph'), { scale: 1.83, y: 55, rotationY: 0, rotationX: 0, rotation: 0 }, { scale: 1, y: 0, rotationY: -18, rotationX: 8, rotation: -3, duration: .75, ease: 'power3.inOut', immediateRender: false }, S + .12);
tl.to(q('-ph'), { rotationY: -7, rotationX: 4, rotation: -1, duration: Math.max(.1, D - (reel ? 1.45 : .9)), ease: 'sine.inOut' }, S + .87);
tl.fromTo(q('-bz') + ',' + q('-is'), { opacity: 0 }, { opacity: 1, duration: .35, immediateRender: false }, S + .15);
tl.fromTo(q('-rl'), { opacity: 0, x: 30 }, { opacity: 1, x: 0, duration: .3, immediateRender: false }, S + .8);
tl.fromTo(q('-hd'), { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .3, immediateRender: false }, S + p.ui);
tl.fromTo(q('-pg'), { scaleX: 0 }, { scaleX: 1, duration: D, ease: 'none', immediateRender: false }, S);
tl.fromTo(q('-bh'), { scale: 0, opacity: 0 }, { scale: 1.15, opacity: 1, duration: .22, ease: 'back.out(3)', immediateRender: false }, S + p.tap);
tl.to(q('-bh'), { scale: 1.4, opacity: 0, duration: .35, ease: 'power2.in' }, S + p.tap + .45);
p.hearts.forEach((t, j) => tl.fromTo(q('-fh' + j), { y: 0, x: 0, opacity: 1, scale: .5 }, { y: -560, x: (j % 2 ? -60 : 50), opacity: 0, scale: 1.15, duration: 1.3, ease: 'power1.out', immediateRender: false }, S + t));
if (reel) { tl.to(q('-ph'), { scale: 1.83, y: 55, rotationY: 0, rotationX: 0, rotation: 0, duration: .5, ease: 'power3.inOut' }, S + D - .55);
  tl.to(q('-bz') + ',' + q('-is') + ',' + q('-rl') + ',' + q('-hd'), { opacity: 0, duration: .3 }, S + D - .5); }
"""


def _phone_defaults(D, reel):
    return {'handle': '@itlamcontent', 'caption': 'Theo dõi để xem thêm 🎬', 'likes': '1.2M', 'comments': '18K',
            'ui': round(D * .3, 2), 'tap': round(D * .45, 2), 'hearts': [round(D * f, 2) for f in (.35, .45, .55, .65, .72)][: 5]}


def _check_html(c):
    i, p = c.id, c.p
    top = 1040 if c.h['top'] < 500 else 170
    items = ''.join(f'<div class="gi" id="{i}-g{j}"><i class="ck"><svg viewBox="0 0 24 24"><path pathLength="1" d="M6 12.5 l4 4 l8 -9"/></svg><em></em></i>'
                    f'<span>{esc(it["text"])}</span><u style="width:{min(760, 28 * len(it["text"]) + 10)}px;transform:scaleX(0)"></u></div>'
                    for j, it in enumerate(p['items']))
    return (f'<div class="frame" id="{i}-f">{c.vid("m")}<div class="glass" id="{i}-gl" style="top:{top}px"><div class="ghead"><span>• {esc(p["title"])}</span>'
            f'<span id="{i}-cn">0 / {len(p["items"])}</span></div>{items}<div class="gbar"><i id="{i}-gb" style="transform:scaleX(0)"></i></div></div>{c.badge}</div>')


_check_js = r"""
const n = p.items.length;
tl.fromTo(q('-gl'), { y: -50, opacity: 0, scale: .96 }, { y: 0, opacity: 1, scale: 1, duration: .45, ease: 'power3.out', immediateRender: false }, S + .2);
p.items.forEach((it, j) => { const g = q('-g' + j), t = it.at;
  tl.to(g + ' .ck', { backgroundColor: '#22c55e', borderColor: '#22c55e', duration: .1 }, S + t);
  tl.fromTo(g + ' .ck', { scale: 1.35 }, { scale: 1, duration: .35, ease: 'back.out(3)', immediateRender: false }, S + t);
  tl.fromTo(g + ' .ck em', { scale: 1, opacity: .9 }, { scale: 1.9, opacity: 0, duration: .45, ease: 'power2.out', immediateRender: false }, S + t);
  tl.to(g + ' .ck path', { strokeDashoffset: 0, duration: .2 }, S + t + .04);
  tl.to(g + ' u', { scaleX: 1, duration: .25, ease: 'power2.out' }, S + t + .1);
  tl.to(g + ' span', { opacity: .5, duration: .25 }, S + t + .1);
  tl.to(q('-gb'), { scaleX: (j + 1) / n, duration: .3, ease: 'power2.out' }, S + t); });
texts(document.querySelector(q('-cn')), S, D, [[0, '0 / ' + n], ...p.items.map((it, j) => [it.at, (j + 1) + ' / ' + n])]);
if (reel) tl.to(q('-gl'), { y: -40, opacity: 0, duration: .3 }, S + D - .35);
"""


def _check_defaults(D, reel):
    ts = even(D, 4, .3, .85)
    return {'title': 'VIỆC CẦN LÀM', 'items': [{'text': t, 'at': a} for t, a in zip(['Bước một', 'Bước hai', 'Bước ba', 'Xong!'], ts)]}


def _hw_html(c):
    i, p = c.id, c.p
    o = f'<div class="frame" id="{i}-f"><div class="fill cork"></div><div class="grain"></div>'
    for j, cl in enumerate(p['clips'][:6]):
        x, y, w = cl['pos']
        pin = '<i class="pin"></i>' if j % 2 == 0 else '<i class="ctape"></i>'
        o += (f'<div class="clipping" id="{i}-c{j}" style="left:{x}px;top:{y}px;width:{w}px">{pin}<h3>{esc(cl["text"])}</h3>'
              f'<p>{esc(cl.get("sub", ""))}</p><span></span><span></span></div>')
    o += f'{c.vid("m")}<div class="vig" id="{i}-vg"></div><div class="cutw">{c.vid("w")}</div>{c.badge}</div>'
    return o


_hw_js = r"""
tl.to(q('-m'), { opacity: 0, duration: .3 }, S + .25);
tl.to(q('-vg'), { opacity: 1, duration: .3 }, S + .25);
const rot = [-4, 5, 3, -5, 2, -3];
p.clips.forEach((cl, j) => { const t = cl.at;
  tl.fromTo(q('-c' + j), { scale: 1.8, opacity: 0, rotation: rot[j] * 3 }, { scale: 1, opacity: 1, rotation: rot[j], duration: .28, ease: 'power4.out', immediateRender: false }, S + t);
  tl.fromTo(q('-f'), { x: j % 2 ? 9 : -9 }, { x: 0, duration: .3, ease: 'elastic.out(1,.3)', immediateRender: false }, S + t + .2); });
"""


def _hw_defaults(D, reel):
    slots = [(40, 200, 430), (640, 150, 400), (30, 930, 410), (650, 960, 400)]
    ts = even(D, 4, .12, .75)
    return {'clips': [{'text': t, 'sub': '', 'at': a, 'pos': s} for t, a, s in zip(['TIÊU ĐỀ MỘT', 'TIÊU ĐỀ HAI', 'TIÊU ĐỀ BA', 'TIÊU ĐỀ BỐN'], ts, slots)]}


def _zt_html(c):
    i = c.id
    hx, ht = c.h['x'], c.h['top']
    cy = ht + 230
    lines = ''.join(f'<line x1="{hx + 260 * math.cos(a):.0f}" y1="{cy + 260 * math.sin(a):.0f}" x2="{hx + 1500 * math.cos(a):.0f}" y2="{cy + 1500 * math.sin(a):.0f}"/>'
                    for a in [k * 2 * math.pi / 28 + (0.05 if k % 2 else 0) for k in range(28)])
    return (f'<div class="frame" id="{i}-f"><div class="zw" id="{i}-z" style="transform-origin:{hx}px {cy}px">{c.vid("m")}</div>'
            f'<svg class="speed" id="{i}-sp" viewBox="0 0 1080 1920" style="transform-origin:{hx}px {cy}px">{lines}</svg>'
            f'<div class="cutw2" id="{i}-ct">{esc(c.p["word"])}</div><div class="flash" id="{i}-fl"></div>{c.badge}</div>')


_zt_js = r"""
tl.fromTo(q('-z'), { scale: 1 }, { scale: 1.1, duration: p.at, ease: 'none', immediateRender: false }, S);
tl.to(q('-z'), { scale: 5.5, filter: 'blur(30px)', duration: D - p.at, ease: 'power3.in' }, S + p.at);
tl.fromTo(q('-sp'), { opacity: 0, scale: .7 }, { opacity: .9, scale: 1.6, duration: D - p.at, ease: 'power2.in', immediateRender: false }, S + p.at);
tl.fromTo(q('-ct'), { scale: .3, opacity: 0 }, { scale: 1, opacity: 1, duration: .32, ease: 'back.out(2.2)', immediateRender: false }, S + p.cut);
tl.fromTo(q('-fl'), { opacity: 0 }, { opacity: .85, duration: .12, immediateRender: false }, S + D - .12);
"""


def _zt_defaults(D, reel):
    return {'at': round(max(.3, D - 1.05), 2), 'cut': round(max(.4, D - .75), 2), 'word': 'CUT'}


def _chart_html(c):
    i, p = c.id, c.p
    bars = ''.join(f'<rect class="bar" x="{20 + j * 62}" y="{250 - hh}" width="40" height="{hh}" rx="8"/>'
                   for j, hh in enumerate([24, 30, 36, 46, 62, 86, 120, 170]))
    grid = ''.join(f'<line class="gl" x1="0" x2="860" y1="{y}" y2="{y}"/>' for y in (40, 110, 180, 250))
    path = 'M20 236 C160 226 240 222 330 200 S520 150 600 112 S760 40 840 14'
    return (f'<div class="frame" id="{i}-f">{c.vid("m")}<div class="stat" id="{i}-st"><div class="slab">{esc(p["label"])}</div>'
            f'<div class="snum" id="{i}-n">0</div><div class="sdelta" id="{i}-dl">▲ {esc(p["badge"])}</div>'
            f'<svg class="chart" viewBox="0 0 860 270"><defs><linearGradient id="{i}-ag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f6bff" stop-opacity=".28"/>'
            f'<stop offset="1" stop-color="#2f6bff" stop-opacity="0"/></linearGradient><clipPath id="{i}-ac"><rect id="{i}-acr" x="0" y="0" width="0" height="270"/></clipPath></defs>'
            f'{grid}{bars}<path d="{path} L840 260 L20 260Z" fill="url(#{i}-ag)" clip-path="url(#{i}-ac)"/>'
            f'<path class="ln" id="{i}-ln" pathLength="1" d="{path}"/><circle class="pulse" id="{i}-pu" cx="840" cy="14" r="14"/><circle class="dt" id="{i}-dt" cx="840" cy="14" r="13"/></svg></div>{c.badge}</div>')


_chart_js = r"""
tl.fromTo(q('-st'), { y: 120, opacity: 0 }, { y: 0, opacity: 1, duration: .45, ease: 'power3.out', immediateRender: false }, S + .4);
const v = p.value, fmt = x => x >= 1e6 ? (x / 1e6).toFixed(x < 1e7 ? 1 : 0) + 'M' : x >= 1000 ? (x < 1e4 ? (x / 1000).toFixed(1) : Math.round(x / 1000)) + 'K' : String(Math.round(x));
P(pp => { document.querySelector(q('-n')).textContent = p.prefix + (pp >= 1 ? fmt(v) + p.suffix : fmt(v * pp)); }, S + p.c0, p.c1 - p.c0, 'power2.out');
tl.fromTo(q('-st') + ' .bar', { scaleY: 0, transformOrigin: '50% 100%' }, { scaleY: 1, stagger: .09, duration: .4, ease: 'back.out(1.6)', immediateRender: false }, S + p.c0);
tl.to(q('-ln'), { strokeDashoffset: 0, duration: p.c1 - p.c0, ease: 'power2.out' }, S + p.c0);
tl.fromTo(q('-acr'), { attr: { width: 0 } }, { attr: { width: 860 }, duration: p.c1 - p.c0, ease: 'power2.out', immediateRender: false }, S + p.c0);
tl.fromTo(q('-dt'), { scale: 0, transformOrigin: '50% 50%' }, { scale: 1, duration: .3, ease: 'back.out(3)', immediateRender: false }, S + p.c1);
tl.fromTo(q('-pu'), { scale: 1, opacity: .8, transformOrigin: '50% 50%' }, { scale: 3, opacity: 0, duration: .7, ease: 'power2.out', immediateRender: false }, S + p.c1);
tl.fromTo(q('-dl'), { scale: .5, opacity: 0 }, { scale: 1, opacity: 1, duration: .3, ease: 'back.out(3)', immediateRender: false }, S + p.c1);
if (reel) tl.to(q('-st'), { y: 120, opacity: 0, duration: .3 }, S + D - .35);
"""


def _chart_defaults(D, reel):
    return {'label': 'Lượt xem', 'value': 100000, 'prefix': '', 'suffix': '+', 'badge': '+100K', 'c0': round(D * .3, 2), 'c1': round(D * .8, 2)}


def _pb_html(c):
    i, p = c.id, c.p
    rnd = random.Random(7)
    wave = ''.join(f'<rect x="{8 + k * 19}" y="{55 - hh / 2:.0f}" width="11" height="{hh:.0f}" rx="5"/>' for k, hh in enumerate(rnd.uniform(14, 90) for _ in range(40)))
    return (f'<div class="frame ed-bg" id="{i}-f"><div class="edbar" id="{i}-eb"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i>'
            f'<b>{esc(p["app"])}</b><span>{esc(p["file"])}</span></div>'
            f'<div class="pb" id="{i}-pb">{c.vid("m")}</div><div class="rend" id="{i}-rd">▶ Rendering…</div>'
            f'<div class="tlp" id="{i}-tl"><div class="ruler"></div>'
            f'<div class="trow"><span>{esc(p["tracks"][0])}</span><div class="track">' + '<i class="tile"></i>' * 5 + '</div></div>'
            f'<div class="trow"><span>{esc(p["tracks"][1])}</span><div class="track" style="width:600px;margin-left:80px"><i class="cap" style="flex:1.3"><i></i><i style="width:60%"></i></i>'
            '<i class="cap"><i></i><i style="width:70%"></i></i><i class="cap" style="flex:1.6"><i></i><i style="width:50%"></i></i></div></div>'
            f'<div class="trow"><span>{esc(p["tracks"][2])}</span><div class="track"><svg class="wave" viewBox="0 0 770 110">{wave}</svg></div></div>'
            f'<div class="phd" id="{i}-ph"></div></div>{c.badge.replace("badge", "badge light")}</div>')


_pb_js = r"""
tl.to(q('-pb'), { x: 259, y: 150, scale: .52, borderRadius: 50, duration: .7, ease: 'power3.inOut' }, S + p.pb);
tl.fromTo(q('-eb') + ',' + q('-tl'), { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .4, stagger: .08, immediateRender: false }, S + p.pb + .3);
tl.fromTo(q('-tl') + ' .track', { scaleX: 0 }, { scaleX: 1, stagger: .12, duration: .45, ease: 'power3.out', immediateRender: false }, S + p.pb + .55);
tl.fromTo(q('-ph'), { x: 0 }, { x: 700, duration: Math.max(.2, D - .6), ease: 'none', immediateRender: false }, S + .6);
tl.fromTo(q('-rd'), { scale: .6, opacity: 0 }, { scale: 1, opacity: 1, duration: .25, ease: 'back.out(2.5)', immediateRender: false }, S + p.pb + 1.0);
if (reel) { tl.to(q('-pb'), { x: 0, y: 0, scale: 1, borderRadius: 0, duration: .5, ease: 'power3.inOut' }, S + D - .55);
  tl.to(q('-rd'), { opacity: 0, duration: .2 }, S + D - .55); }
"""


def _pb_defaults(D, reel):
    return {'app': 'Motion Studio', 'file': 'video.html', 'tracks': ['Video', 'Phụ đề', 'Nhạc'], 'pb': .2}


def _gs_html(c):
    i, p = c.id, c.p
    rnd = random.Random(12)
    if p['bg'] == 'sunset':
        layer = f'<div class="fill gs-layer sunset" id="{i}-sp"><div class="sun"></div></div>'
    else:
        stars = ''.join(f'<circle class="{"tw" if k < 24 else ""}" cx="{rnd.uniform(0, 1080):.0f}" cy="{rnd.uniform(0, 1920):.0f}" r="{rnd.choice([1.6, 2.4, 3.4, 4.6])}" fill="#fff" opacity="{rnd.uniform(.4, 1):.2f}"/>' for k in range(120))
        layer = (f'<div class="fill gs-layer space" id="{i}-sp"><div class="nebula" style="left:-200px;top:900px;width:900px;height:700px;background:#c03cff"></div>'
                 '<div class="nebula" style="left:500px;top:200px;width:700px;height:600px;background:#3c6bff"></div>'
                 f'<svg viewBox="0 0 1080 1920" class="fill">{stars}<defs><radialGradient id="{i}-pl" cx=".35" cy=".35"><stop offset="0" stop-color="#ffb36b"/><stop offset="1" stop-color="#d1365f"/></radialGradient></defs>'
                 f'<circle cx="850" cy="400" r="130" fill="url(#{i}-pl)"/><ellipse cx="850" cy="400" rx="215" ry="42" fill="none" stroke="#ffd6a0" stroke-width="9" opacity=".8" transform="rotate(-18 850 400)"/></svg></div>')
    shark = ('<svg class="shark" id="' + i + '-sk" viewBox="0 0 200 90"><defs><linearGradient id="' + i + '-sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb3d6"/><stop offset="1" stop-color="#5d7299"/></linearGradient></defs>'
             '<path d="M8 52 C40 30 110 22 160 40 L196 18 L184 50 L198 78 L160 60 C110 76 50 74 8 52Z" fill="url(#' + i + '-sg)"/><path d="M92 30 L112 0 L122 32Z" fill="#7d91b8"/>'
             '<path d="M20 58 C60 66 110 66 150 58" stroke="#e9eef7" stroke-width="5" fill="none"/><circle cx="40" cy="48" r="4" fill="#1b2340"/></svg>') if p.get('prop') == 'shark' else ''
    return (f'<div class="frame" id="{i}-f"><div class="fill green"></div>{layer}<div class="gs-edge" id="{i}-ed"></div>{shark}'
            f'{c.vid("m")}<div class="cutw">{c.vid("w")}</div><div class="kchip" id="{i}-kc"><i id="{i}-kd"></i><span id="{i}-kt"></span></div>{c.badge}</div>')


_gs_js = r"""
tl.fromTo(q('-m'), { clipPath: 'inset(0% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 100% 0%)', duration: .5, ease: 'power2.inOut', immediateRender: false }, S + .3);
tl.fromTo(q('-kc'), { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: .3, immediateRender: false }, S + .35);
tl.to(q('-sp'), { clipPath: 'inset(0% 0% 0% 0%)', duration: .55, ease: 'power3.inOut' }, S + p.at);
tl.fromTo(q('-ed'), { y: 0, opacity: 0 }, { y: 1910, opacity: 1, duration: .55, ease: 'power3.inOut', immediateRender: false }, S + p.at);
tl.to(q('-ed'), { opacity: 0, duration: .1 }, S + p.at + .55);
const tw = document.querySelectorAll(q('-sp') + ' .tw');
if (tw.length) P(pp => { const t = pp * D; tw.forEach((el, k) => el.setAttribute('opacity', (.55 + .45 * Math.sin(t * 5 + k * 1.7)).toFixed(2))); }, S, D);
if (document.querySelector(q('-sk'))) tl.fromTo(q('-sk'), { x: 700, y: -200, rotation: 25, opacity: 1 }, { x: 80, y: 1100, rotation: 75, opacity: 1, duration: 1.5, ease: 'power2.in', immediateRender: false }, S + p.shark);
texts(document.querySelector(q('-kt')), S, D, [[0, p.label1], [p.at, p.label2]]);
P(pp => { document.querySelector(q('-kd')).style.background = pp * D >= p.at ? '#7a3cff' : '#14b04a'; }, S, D);
if (reel) tl.to(q('-kc'), { opacity: 0, duration: .25 }, S + D - .3);
"""


def _gs_defaults(D, reel):
    return {'bg': 'space', 'at': round(D * .55, 2), 'label1': 'NỀN: PHÔNG XANH', 'label2': 'NỀN: VŨ TRỤ', 'prop': '', 'shark': round(D * .4, 2)}


def _torn(rnd, x0, y0, x1, y1, step=34, amp=12):
    pts = []
    for x in range(x0, x1 + 1, step): pts.append((x, y0 + rnd.uniform(-amp, amp)))
    for y in range(y0, y1 + 1, step): pts.append((x1 + rnd.uniform(-amp, amp), y))
    for x in range(x1, x0 - 1, -step): pts.append((x, y1 + rnd.uniform(-amp, amp)))
    for y in range(y1, y0 - 1, -step): pts.append((x0 + rnd.uniform(-amp, amp), y))
    return ' '.join(f'{a:.0f},{b:.0f}' for a, b in pts)


def _pc_html(c):
    i, p = c.id, c.p
    rnd = random.Random(13)
    return (f'<div class="frame" id="{i}-f"><div class="fill kraft"></div><div class="grain"></div>'
            f'<svg class="sheet" id="{i}-sh" viewBox="0 0 1080 1920"><polygon points="{_torn(rnd, 110, 230, 980, 1560)}" fill="#fbf8f1" transform="rotate(3 540 900)" filter="drop-shadow(0 10px 12px rgba(60,40,0,.2))"/>'
            '<path d="M880 170 L905 230 L970 232 L918 270 L938 334 L880 296 L822 334 L842 270 L790 232 L855 230Z" fill="#ffcf3f" transform="rotate(10 880 260)"/>'
            '<circle cx="120" cy="1540" r="90" fill="#3f7bff"/><rect x="860" y="1380" width="160" height="160" fill="#ff5a6e" transform="rotate(14 940 1460)"/></svg>'
            f'<div class="tape" style="left:110px;top:200px;transform:rotate(-24deg)"></div><div class="tape" style="left:720px;top:180px;transform:rotate(20deg)"></div>'
            f'{c.vid("m")}<div class="stk" id="{i}-sk">{c.vid("s")}</div>'
            f'<div class="tape" id="{i}-tp" style="left:420px;top:1690px;transform:rotate(-6deg);width:290px"></div>{c.badge}</div>')


_pc_js = r"""
tl.to(q('-m'), { opacity: 0, duration: .25 }, S + .3);
tl.fromTo(q('-sk'), { scale: 1.15, rotation: -9, opacity: 0, transformOrigin: '50% 60%' }, { scale: 1, rotation: -2, opacity: 1, duration: .24, ease: 'steps(3)', immediateRender: false }, S + p.slap);
tl.fromTo(q('-sh'), { rotation: 2, transformOrigin: '50% 50%' }, { rotation: 0, duration: .24, ease: 'steps(3)', immediateRender: false }, S + p.slap - .1);
const seq = [-2, -1.2, -2.6, -1.6, -2.2], sq2 = [0, .5, -.4, .3, -.2];
for (let t = p.slap + .4, j = 0; t < D - .2; t += .17, j++) { tl.set(q('-sk'), { rotation: seq[j % 5], y: (j % 3) - 1 }, S + t); tl.set(q('-sh'), { rotation: sq2[j % 5] }, S + t); }
tl.fromTo(q('-tp'), { scale: 1.6, opacity: 0 }, { scale: 1, opacity: 1, duration: .18, ease: 'steps(2)', immediateRender: false }, S + p.slap + .3);
"""


def _pc_defaults(D, reel):
    return {'slap': .35}


def _db_html(c):
    i, p = c.id, c.p
    x, t = clamp(c.h['x'], 250, 830), c.h['top']
    star = lambda cx, cy, r: 'M' + ' L'.join(f'{cx + (r if k % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + k * math.pi / 5):.0f} {cy + (r if k % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + k * math.pi / 5):.0f}' for k in range(10)) + ' Z'
    hx, hy = min(x + 250, 990), t + 190
    sx, sy = max(x - 270, 90), t + 300
    ax0, ay0 = min(x + 330, 1000), t + 900
    return (f'<div class="frame" id="{i}-f"><div class="fill" style="background:#7c7c7c"></div><div class="grain" style="opacity:.5"></div>'
            f'<svg width="0" height="0" style="position:absolute"><filter id="{i}-boil"><feTurbulence id="{i}-tb" type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="1"/>'
            '<feDisplacementMap in="SourceGraphic" scale="10"/></filter></svg>'
            f'{c.vid("m")}<div class="stk" id="{i}-sk">{c.vid("s")}</div>'
            f'<svg class="doodles" viewBox="0 0 1080 1920" filter="url(#{i}-boil)">'
            f'<path id="{i}-d0" pathLength="1" style="stroke:#ffd23f" d="M{x - 135} {t - 8} L{x - 150} {t - 140} L{x - 80} {t - 70} L{x - 25} {t - 170} L{x + 35} {t - 76} L{x + 100} {t - 156} L{x + 120} {t - 10} Z"/>'
            f'<path id="{i}-d1" pathLength="1" style="stroke:#fff" d="{star(sx, sy, 80)}"/>'
            f'<path id="{i}-d2" pathLength="1" style="stroke:#ff5d95" d="M{hx} {hy + 90} C{hx - 80} {hy + 30} {hx - 90} {hy - 50} {hx - 40} {hy - 62} C{hx - 12} {hy - 70} {hx} {hy - 40} {hx} {hy - 26} C{hx + 6} {hy - 50} {hx + 30} {hy - 72} {hx + 60} {hy - 50} C{hx + 100} {hy - 20} {hx + 70} {hy + 40} {hx} {hy + 90}Z"/>'
            f'<path id="{i}-d3" pathLength="1" style="stroke:#fff" d="M{x - 190} {t + 40} l-46 -34 M{x - 205} {t + 100} l-58 -6 M{x + 170} {t + 30} l40 -40 M{x + 190} {t + 90} l56 -12"/>'
            f'<path id="{i}-d4" pathLength="1" style="stroke:#fff" d="M{ax0} {ay0} C{ax0 + 20} {ay0 - 180} {ax0 - 60} {ay0 - 300} {x + 170} {t + 470} M{x + 160} {t + 430} L{x + 166} {t + 476} L{x + 210} {t + 466}"/>'
            f'<text id="{i}-d5" x="{min(ax0 - 40, 900)}" y="{ay0 + 150}" text-anchor="middle" class="hand">{esc(p["word"])}</text></svg>{c.badge}</div>')


_db_js = r"""
tl.to(q('-m'), { opacity: 0, duration: .25 }, S + .15);
tl.fromTo(q('-sk'), { opacity: 0 }, { opacity: 1, duration: .15, immediateRender: false }, S + .12);
for (let t = 0, j = 0; t < D; t += .1, j++) tl.set(q('-tb'), { attr: { seed: (j % 4) + 1 } }, S + t);
[['-d0', p.crown], ['-d1', p.star], ['-d2', p.heart], ['-d3', p.lines], ['-d4', p.arrow]].forEach(([d, t]) => tl.to(q(d), { strokeDashoffset: 0, duration: .38, ease: 'power1.inOut' }, S + t));
tl.fromTo(q('-d5'), { opacity: 0, scale: .4, transformOrigin: '50% 50%' }, { opacity: 1, scale: 1, duration: .3, ease: 'back.out(3)', immediateRender: false }, S + p.at);
"""


def _db_defaults(D, reel):
    return {'word': 'wow!', 'crown': .25, 'star': .5, 'heart': .75, 'lines': .95, 'arrow': round(D * .45, 2), 'at': round(D * .62, 2)}


def _vt_html(c):
    i, p = c.id, c.p
    col1, col2 = p['color'], p['color2']
    return (f'<div class="frame" id="{i}-f"><div class="fill vt-bg"></div>'
            f'<svg class="tun" viewBox="0 0 1080 1920"><defs><linearGradient id="{i}-lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{col1}"/><stop offset="1" stop-color="{col2}"/></linearGradient></defs>'
            f'<g stroke="url(#{i}-lg)">' + ''.join(f'<rect id="{i}-r{j}"/>' for j in range(12)) + ''.join(f'<line id="{i}-l{j}"/>' for j in range(8)) + '</g></svg>'
            f'{c.vid("m")}<div class="dz" id="{i}-dz">{c.vid("w")}</div>{c.badge}</div>')


_vt_js = r"""
const vp = [h.x, h.top + 600];
tl.to(q('-m'), { opacity: 0, duration: .3 }, S + .25);
tl.fromTo(q('-dz'), { scale: 1.1 }, { scale: .93, duration: D, ease: 'sine.inOut', immediateRender: false }, S);
[[0, 0], [1080, 0], [0, 1920], [1080, 1920], [540, 0], [540, 1920], [0, 960], [1080, 960]].forEach(([x, y], j) => gsap.set(q('-l' + j), { attr: { x1: x, y1: y, x2: vp[0], y2: vp[1] }, opacity: j < 4 ? 1 : .45 }));
P(pp => { const ph = pp * D * 1.2;
  for (let j = 0; j < 12; j++) { const z = ((j + ph) % 12) / 12, f = .025 + Math.pow(z, 2.4) * 1.3;
    const cx = vp[0] + (540 - vp[0]) * z, cy = vp[1] + (960 - vp[1]) * z, w = 1080 * f, hh = 1920 * f;
    gsap.set(q('-r' + j), { attr: { x: cx - w / 2, y: cy - hh / 2, width: w, height: hh }, opacity: Math.min(1, z * 5) }); } }, S, D, 'sine.inOut');
"""


def _vt_defaults(D, reel):
    return {'color': '#2f6bff', 'color2': '#8b5cf6'}


def _cs_html(c):
    i, p = c.id, c.p
    title = p['title']
    fs = int(min(330, 1000 / (len(title) * .66)))
    lines = '<br>'.join(f'<span>{esc(l["text"])}</span>' for l in p['lines'])
    return (f'<div class="frame" id="{i}-f"><div class="fill cream"></div><div class="grain" style="opacity:.25"></div>'
            f'<div class="mast" id="{i}-ms" style="font-size:{fs}px">' + ''.join(f'<span>{esc(ch) if ch != " " else "&nbsp;"}</span>' for ch in title) + '</div>'
            f'<div class="issue" style="top:{34 + int(fs * .98) + 8}px"><span>{esc(p["issue"])}</span><b>{esc(p["date"])}</b></div>'
            f'{c.vid("m")}<div class="cutw" style="filter:drop-shadow(0 24px 30px rgba(60,30,0,.25))">{c.vid("w")}</div>'
            f'<div class="big17" id="{i}-nb">{esc(p["number"])}</div><div class="cl" id="{i}-cl">{lines}</div>'
            f'<div class="qt" id="{i}-qt">{esc(p["quote"])}</div>'
            f'<div class="band" id="{i}-bd">{esc(p["band"])}<i class="bc"></i></div><div class="sheen" id="{i}-sn"></div>{c.badge}</div>')


_cs_js = r"""
tl.to(q('-m'), { opacity: 0, duration: .25 }, S + .1);
tl.fromTo(q('-f'), { scale: 1 }, { scale: reel ? 1 : 1.035, duration: D, ease: 'none', immediateRender: false }, S);
tl.fromTo(q('-ms') + ' span', { y: -240, opacity: 0 }, { y: 0, opacity: 1, stagger: .06, duration: .42, ease: 'back.out(1.6)', immediateRender: false }, S + .12);
const ls = document.querySelectorAll(q('-cl') + ' span');
p.lines.forEach((l, j) => tl.fromTo(ls[j], { x: -90, opacity: 0 }, { x: 0, opacity: 1, duration: .3, ease: 'power3.out', immediateRender: false }, S + l.at));
tl.fromTo(q('-nb'), { scale: 2.6, opacity: 0, transformOrigin: '30% 50%' }, { scale: 1, opacity: 1, duration: .3, ease: 'power4.out', immediateRender: false }, S + p.n_at);
tl.fromTo(q('-qt'), { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: .35, immediateRender: false }, S + p.quote_at);
tl.fromTo(q('-bd'), { y: 150, opacity: 0 }, { y: 0, opacity: 1, duration: .35, ease: 'power3.out', immediateRender: false }, S + p.band_at);
tl.fromTo(q('-sn'), { x: 0 }, { x: 2400, duration: .9, ease: 'power2.inOut', immediateRender: false }, S + .65);
"""


def _cs_defaults(D, reel):
    return {'title': 'TRINH HAO', 'issue': 'ISSUE 17', 'date': '$0', 'number': '17',
            'lines': [{'text': 'DÒNG MỘT.', 'at': round(D * .2, 2)}, {'text': 'DÒNG HAI.', 'at': round(D * .32, 2)}],
            'quote': '', 'band': 'TRINH HAO IT · @ITLAMCONTENT', 'n_at': round(D * .45, 2), 'quote_at': round(D * .58, 2), 'band_at': round(D * .7, 2)}


def _gt_html(c):
    i, p = c.id, c.p
    text = p['text']
    fs = int(min(300, 980 / (len(text) * .6)))
    chips = ''.join(f'<div class="gchip" id="{i}-ch{j}" style="left:{ch.get("x", 560 if j % 2 == 0 else 70)}px;top:{ch.get("y", 1050 + j * 260)}px">{esc(ch["text"])}</div>'
                    for j, ch in enumerate(p['chips']))
    return (f'<div class="frame" id="{i}-f"><div class="fill glassbg"></div>'
            f'<div class="blob" id="{i}-b1" style="left:-160px;top:1000px;background:#ff8bd0"></div><div class="blob" id="{i}-b2" style="left:560px;top:80px;background:#5fd0ff"></div>'
            f'{c.vid("m")}<div class="gpanel" id="{i}-gp"><i id="{i}-sw"></i></div>'
            f'<div class="gtype" id="{i}-gt" style="font-size:{fs}px;top:{p.get("y", 260)}px">{esc(text)}</div>'
            f'<div class="cutw" style="filter:drop-shadow(0 30px 40px rgba(40,0,120,.35))">{c.vid("w")}</div>{chips}{c.badge}</div>')


_gt_js = r"""
tl.to(q('-m'), { opacity: 0, duration: .3 }, S + .25);
tl.fromTo(q('-b1'), { x: 0, y: 0 }, { x: 220, y: -280, duration: D, ease: 'sine.inOut', immediateRender: false }, S);
tl.fromTo(q('-b2'), { x: 0, y: 0 }, { x: -200, y: 300, duration: D, ease: 'sine.inOut', immediateRender: false }, S);
tl.fromTo(q('-gp'), { y: 120, opacity: 0, scale: .94 }, { y: 0, opacity: 1, scale: 1, duration: .5, ease: 'power3.out', immediateRender: false }, S + .35);
tl.fromTo(q('-sw'), { x: 0 }, { x: 1800, duration: 1.1, ease: 'power2.inOut', immediateRender: false }, S + p.at + .1);
tl.fromTo(q('-gt'), { scale: 1.45, opacity: 0, filter: 'blur(16px)' }, { scale: 1, opacity: 1, filter: 'blur(0px)', duration: .45, ease: 'power3.out', immediateRender: false }, S + p.at);
p.chips.forEach((ch, j) => tl.fromTo(q('-ch' + j), { y: 50, opacity: 0, scale: .8 }, { y: 0, opacity: 1, scale: 1, duration: .35, ease: 'back.out(2)', immediateRender: false }, S + ch.at));
"""


def _gt_defaults(D, reel):
    return {'text': 'WOW', 'at': round(D * .3, 2), 'chips': []}


# ----------------------------------------------------------------------------------------- registry
def S_(t, s, g):
    return (round(t, 3), s, g)


FX = {
    'orbit': dict(name_vi='Quỹ đạo', cut=False, sticker=False, defaults=_orbit_defaults, html=_orbit_html, js=_orbit_js,
                  sfx=lambda c: [S_(-.1, 'whoosh-short', .5)] + [S_(.35 + k * .12, 'pop', .3) for k in range(len(c.p['icons']))]),
    'couch-wall': dict(name_vi='Tường tranh', cut=True, sticker=False, defaults=_couch_defaults, html=_couch_html, js=_couch_js,
                       sfx=lambda c: [S_(.14, 'whoosh-short', .45)] + [S_(.5 + k * .1, 'pop', .35) for k in range(len(c.p['posters']))]),
    'ui-world': dict(name_vi='Thế giới UI', cut=False, sticker=False, defaults=_ui_defaults, html=_ui_html, js=_ui_js,
                     sfx=lambda c: [S_(-.04, 'whoosh-short', .45), S_(c.p['chip'], 'pop', .5), S_(c.p['send'], 'pop', .6), S_(c.p['done'], 'ding', .3)]),
    'frame-break': dict(name_vi='Phá khung', cut=True, sticker=False, defaults=_fb_defaults, html=_fb_html, js=_fb_js,
                        sfx=lambda c: [S_(c.p['at'] - .16, 'whoosh', .5), S_(c.p['at'] + .42, 'thud', .35)]),
    'digital-zoom': dict(name_vi='Zoom số', cut=False, sticker=False, defaults=_dz_defaults, html=_dz_html, js=_dz_js,
                         sfx=lambda c: [S_(z['at'] - .16, 'whoosh-short', .45) for z in c.p['zooms']] + [S_(z['at'] - .45, 'pop', .2) for z in c.p['zooms']]),
    'phone': dict(name_vi='Khung điện thoại', cut=False, sticker=False, defaults=_phone_defaults, html=_phone_html, js=_phone_js,
                  sfx=lambda c: [S_(-.04, 'whoosh', .45), S_(c.p['tap'], 'pop', .6)] + [S_(t, 'pop', .18) for t in c.p['hearts']]),
    'checklist': dict(name_vi='Checklist', cut=False, sticker=False, defaults=_check_defaults, html=_check_html, js=_check_js,
                      sfx=lambda c: [S_(.04, 'whoosh-short', .35)] + [S_(it['at'], 'pop', .55) for it in c.p['items']] + [S_(c.p['items'][-1]['at'], 'ding', .3)]),
    'headline-wall': dict(name_vi='Tường báo', cut=True, sticker=False, defaults=_hw_defaults, html=_hw_html, js=_hw_js,
                          sfx=lambda c: [S_(cl['at'], 'thud', .3) for cl in c.p['clips']] + [S_(cl['at'], 'pop', .3) for cl in c.p['clips']]),
    'zoom-through': dict(name_vi='Zoom xuyên cắt', cut=False, sticker=False, defaults=_zt_defaults, html=_zt_html, js=_zt_js,
                         sfx=lambda c: [S_(c.p['at'] - .16, 'whoosh', .6), S_(c.p['cut'], 'thud', .45)]),
    'chart-grow': dict(name_vi='Biểu đồ mọc', cut=False, sticker=False, defaults=_chart_defaults, html=_chart_html, js=_chart_js,
                       sfx=lambda c: [S_(.25, 'whoosh-short', .35), S_(c.p['c1'], 'ding', .4)]),
    'pull-back': dict(name_vi='Lùi lộ khung', cut=False, sticker=False, defaults=_pb_defaults, html=_pb_html, js=_pb_js,
                      sfx=lambda c: [S_(c.p['pb'] - .16, 'whoosh', .5), S_(c.p['pb'] + 1.0, 'pop', .3)]),
    'green-screen': dict(name_vi='Phông xanh', cut=True, sticker=False, defaults=_gs_defaults, html=_gs_html, js=_gs_js,
                         sfx=lambda c: [S_(.14, 'whoosh-short', .4), S_(c.p['at'], 'sparkle', .45)] + ([S_(c.p['shark'], 'whistle-down', .35)] if c.p.get('prop') == 'shark' else [])),
    'paper-cut': dict(name_vi='Giấy cắt', cut=True, sticker=True, defaults=_pc_defaults, html=_pc_html, js=_pc_js,
                      sfx=lambda c: [S_(c.p['slap'], 'thud', .45), S_(c.p['slap'] + .3, 'pop', .4)]),
    'doodle-boil': dict(name_vi='Nét vẽ rung', cut=True, sticker=True, defaults=_db_defaults, html=_db_html, js=_db_js,
                        sfx=lambda c: [S_(c.p['crown'], 'twinkle', .4), S_(c.p['heart'], 'pop', .35), S_(c.p['arrow'], 'pop', .3), S_(c.p['at'], 'pop', .45)]),
    'vertigo': dict(name_vi='Vertigo', cut=True, sticker=False, defaults=_vt_defaults, html=_vt_html, js=_vt_js,
                    sfx=lambda c: [S_(.0, 'whoosh', .5)]),
    'cover-story': dict(name_vi='Bìa tạp chí', cut=True, sticker=False, defaults=_cs_defaults, html=_cs_html, js=_cs_js,
                        sfx=lambda c: [S_(.0, 'whoosh-short', .4), S_(.5, 'thud', .4), S_(c.p['n_at'], 'thud', .4)] + [S_(l['at'], 'pop', .35) for l in c.p['lines']]),
    'glass-type': dict(name_vi='Chữ kính', cut=True, sticker=False, defaults=_gt_defaults, html=_gt_html, js=_gt_js,
                       sfx=lambda c: [S_(.2, 'whoosh-short', .35), S_(c.p['at'], 'sparkle', .45)] + [S_(ch['at'], 'pop', .35) for ch in c.p['chips']]),
}
def norm(x):
    """Lowercase, drop Vietnamese accents, keep letters/digits: 'Phá khung' -> 'phakhung', '04' -> '4'."""
    import unicodedata
    x = unicodedata.normalize('NFD', str(x).lower().replace('đ', 'd'))
    x = ''.join(ch for ch in x if ch.isalnum() and not unicodedata.combining(ch))
    return x.lstrip('0') or x


ALIASES = {}
for _n, (_k, _v) in enumerate(FX.items(), 1):
    for _a in (_k, _v['name_vi'], str(_n)):
        ALIASES[norm(_a)] = _k
