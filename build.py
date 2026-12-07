"""Gộp các trang trong src/ thành index.html (tiếng Việt) và src/en/ thành en.html (tiếng Anh), mỗi bản có tab và nút chuyển ngôn ngữ.

Mỗi trang nguồn được nhúng nguyên vẹn vào một <iframe srcdoc>, nên CSS và JS
của hai trang không đụng nhau. Chạy:  python build.py
"""
import html
from pathlib import Path

ROOT = Path(__file__).parent
# (khóa, nhãn tiếng Việt, nhãn tiếng Anh); nguồn: src/<khóa>.html và src/en/<khóa>.html
TABS = [
    ("danh-gia", "Đánh giá đầu tư", "Investment review"),
    ("khac-biet", "Khác biệt ba phiên bản", "Edition differences"),
    ("dam-phan", "Hỗ trợ & đàm phán", "Support & negotiation"),
    ("tinh-huong", "Tình huống sự cố", "Incident scenarios"),
    ("so-sanh", "So sánh & SLA", "Comparison & SLA"),
]
# (mã, tệp đầu ra, thư mục nguồn, chỉ số nhãn, nhãn tablist, tiêu đề)
LANGS = [
    ("vi", "index.html", "src", 1, "Nội dung", "FPT Play × Tetrate Enterprise Gateway"),
    ("en", "en.html", "src/en", 2, "Contents", "FPT Play × Tetrate Enterprise Gateway"),
]

# Trong iframe srcdoc, link "#c1" được hiểu theo URL trang ngoài, nên bấm vào sẽ
# tải cả trang ngoài vào trong tab. Chặn lại và tự cuộn tới mục đó.
ANCHOR_FIX = """<script>
document.addEventListener('click',e=>{
  const a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a)return;
  e.preventDefault();
  const t=document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)));
  if(t)t.scrollIntoView();else scrollTo(0,0);
});
</script>
</body>"""


SRC_CSS = """<style>
.src{margin:40px 0 0;padding:18px 20px;border-radius:16px;background:#fff;box-shadow:0 1px 2px rgba(15,27,45,.05),0 14px 36px -18px rgba(15,27,45,.22);font-size:13.5px;line-height:1.55;color:#47536B;font-family:"Be Vietnam Pro",ui-sans-serif,system-ui,sans-serif}
.src-h{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#7A859A;margin-bottom:10px;font-weight:700}
.src ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.src li{display:grid;grid-template-columns:152px minmax(0,1fr);gap:12px;align-items:start}
.src li i,.src-legend i{font-style:normal;font-weight:700;font-size:12px;padding:3px 10px;border-radius:999px;justify-self:start;white-space:nowrap}
.src li.doc i,.src-legend i.doc{background:#E3F3EE;color:#0D7A63}
.src li.judge i,.src-legend i.judge{background:#E6ECFA;color:#2A57C2}
.src li.assume i,.src-legend i.assume{background:#FBF1DF;color:#A8650A}
.src li.gap i,.src-legend i.gap{background:#FBE9E9;color:#C23A3A}
.src a{color:#2A57C2;text-decoration:underline;text-underline-offset:2px;word-break:break-word}
.src .lk{display:block;margin-top:2px}
.src-legend{margin:48px 0 0;padding:16px 20px;border-radius:16px;border:1px dashed #D2D8E2;font-size:13.5px;color:#47536B;line-height:1.9;font-family:"Be Vietnam Pro",ui-sans-serif,system-ui,sans-serif}
.src-legend i{padding:2px 9px}
td a,.mx a{color:#2A57C2;text-decoration:underline;text-underline-offset:2px}
@media (max-width:620px){.src li{grid-template-columns:minmax(0,1fr)}}
</style>
</head>"""

def page(src):
    text = (ROOT / src).read_text(encoding="utf-8")
    assert text.count("</body>") == 1 and text.count("</head>") == 1, src
    text = text.replace("</head>", SRC_CSS, 1).replace("</body>", ANCHOR_FIX)
    return html.escape(text, quote=True)


def build(code, out, src_dir, li, tablist_label, title):
    tabs = [(t[0], t[li]) for t in TABS]
    buttons = "".join(
        f'<button role="tab" id="t-{k}" data-tab="{k}" aria-controls="p-{k}" aria-selected="false">{html.escape(label)}</button>'
        for k, label in tabs
    )
    frames = "\n".join(
        f'<iframe role="tabpanel" id="p-{k}" data-tab="{k}" aria-labelledby="t-{k}" title="{html.escape(label)}" '
        f'srcdoc="{page(f"{src_dir}/{k}.html")}"></iframe>'
        for k, label in tabs
    )
    langs = "".join(
        f'<a href="{o}" data-lang="{c}" hreflang="{c}" lang="{c}"'
        + (' aria-current="true"' if c == code else "")
        + f'>{c.upper()}</a>'
        for c, o, *_ in LANGS
    )
    doc = f"""<!DOCTYPE html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@500;600;700&display=swap" rel="stylesheet">
<style>
:root{{--bar:48px;--top:env(safe-area-inset-top,0px);color-scheme:light}}
html,body{{margin:0;height:100%;overflow:hidden;background:#F5F6F8}}
.bar{{position:fixed;inset:0 0 auto;height:calc(var(--bar) + var(--top));padding-top:var(--top);display:flex;align-items:stretch;background:#0F1B2D;z-index:2}}
.tabs-scroll{{flex:1;min-width:0;overflow-x:auto;scrollbar-width:none;display:flex}}
.tabs-scroll::-webkit-scrollbar{{display:none}}
.tabs{{display:flex;align-items:stretch;gap:4px;margin:0 auto;padding:0 12px}}
.tabs button{{font:600 14px/1 "Be Vietnam Pro",ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#A9B4C8;background:none;border:0;border-bottom:3px solid transparent;border-top:3px solid transparent;padding:0 16px;cursor:pointer;white-space:nowrap;transition:color .2s,border-color .2s}}
.tabs button:hover{{color:#fff}}
.tabs button[aria-selected=true]{{color:#fff;border-bottom-color:#E4501B}}
.tabs button:focus-visible,.lang a:focus-visible{{outline:2px solid #fff;outline-offset:-4px;border-radius:6px}}
.lang{{flex:none;display:flex;align-items:center;gap:2px;padding:0 12px 0 10px;border-left:1px solid rgba(255,255,255,.12)}}
.lang a{{font:700 12.5px/1 "Be Vietnam Pro",ui-sans-serif,system-ui,sans-serif;color:#A9B4C8;text-decoration:none;padding:7px 9px;border-radius:7px;letter-spacing:.04em}}
.lang a:hover{{color:#fff}}
.lang a[aria-current]{{background:#fff;color:#0F1B2D}}
iframe{{position:fixed;left:0;top:calc(var(--bar) + var(--top));width:100%;height:calc(100% - var(--bar) - var(--top));border:0;visibility:hidden}}
iframe.on{{visibility:visible}}
</style>
</head>
<body>
<div class="bar">
  <div class="tabs-scroll"><div class="tabs" role="tablist" aria-label="{html.escape(tablist_label)}">{buttons}</div></div>
  <nav class="lang" aria-label="Language / Ngôn ngữ">{langs}</nav>
</div>
{frames}
<script>
const tabs=[...document.querySelectorAll('.tabs button')],frames=[...document.querySelectorAll('iframe')],langs=[...document.querySelectorAll('.lang a')];
function show(k,push){{
  if(!tabs.some(t=>t.dataset.tab===k))k=tabs[0].dataset.tab;
  tabs.forEach(t=>t.setAttribute('aria-selected',t.dataset.tab===k));
  frames.forEach(f=>f.classList.toggle('on',f.dataset.tab===k));
  langs.forEach(a=>a.href=a.getAttribute('href').split('#')[0]+'#'+k);
  const cur=tabs.find(t=>t.dataset.tab===k);cur&&cur.scrollIntoView({{block:'nearest',inline:'nearest'}});
  if(push)history.replaceState(null,'','#'+k);
}}
tabs.forEach((t,i)=>{{
  t.addEventListener('click',()=>show(t.dataset.tab,true));
  t.addEventListener('keydown',e=>{{
    const d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;
    const n=tabs[(i+d+tabs.length)%tabs.length];n.focus();show(n.dataset.tab,true);
  }});
}});
addEventListener('hashchange',()=>show(location.hash.slice(1)));
show(location.hash.slice(1));
</script>
</body>
</html>
"""
    (ROOT / out).write_text(doc, encoding="utf-8", newline="\n")
    print("built", out, (ROOT / out).stat().st_size, "bytes")


for spec in LANGS:
    if spec[0] != "vi" and not all((ROOT / spec[2] / f"{t[0]}.html").exists() for t in TABS):
        print("skip", spec[1], "(missing translations in", spec[2] + ")")
        continue
    build(*spec)

(ROOT / "khac-biet.html").write_text(
    '<!DOCTYPE html><meta charset="utf-8"><title>Đã chuyển</title>'
    '<meta http-equiv="refresh" content="0;url=./#khac-biet">'
    '<a href="./#khac-biet">Trang này đã gộp vào trang chính</a>\n',
    encoding="utf-8", newline="\n",
)
