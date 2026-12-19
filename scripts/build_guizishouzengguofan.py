#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成《汉奸刽子手曾国藩的一生》阅读模块（guizishouzengguofan/）。

数据源：guizishouzengguofan/guizishouzengguofan.json（按原文章节拆分）
页面结构参考 shijing/ 与 chuci/：目录页 + 每节独立正文页，复用 ../gushi/gushi.css 与 ../gushi/gushi.js。
目录页样式取自 maoxuan/index.html 的 <style>，配色改为「靛青 + 暗金」。

用法：python3 scripts/build_guizishouzengguofan.py
"""

import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "guizishouzengguofan" / "guizishouzengguofan.json"
OUT = ROOT / "guizishouzengguofan"
SITE = "https://www.justgame.top"
DOMAIN_PATH = "/guizishouzengguofan"
BOOK = "汉奸刽子手曾国藩的一生"

COLOR_MAP = [
    ("#b91c1c", "#33556b"),
    ("rgba(185,28,28,", "rgba(51,85,107,"),
    ("#e08a2e", "#b08a4a"),
    ("#f8f0f0", "#eef2f6"),
    ("#f3e7e7", "#e7edf2"),
    ("#f0f4f8", "#f1f5f8"),
    ("rgba(250,242,242", "rgba(240,245,248"),
]

HEAD_ICON = (
    '<svg fill="none" height="30" stroke="currentColor" stroke-linecap="round" '
    'stroke-linejoin="round" stroke-width="2" viewBox="0 0 24 24" width="30" '
    'xmlns="http://www.w3.org/2000/svg"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path>'
    '<path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg>'
)

EXTRA_CSS = """
        .header-title { min-width: 0; align-items: center; line-height: 1.25; }
        .header-title .ht-text { min-width: 0; }
        .chapter-grid { grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); }
        .chapter-item { padding: 11px 13px; }
        .chapter-item .ch-sub { display: block; font-size: 11px; opacity: .68; margin-top: 3px; }
        .src-note { text-align: center; padding: 4px 0 16px; font-size: 12px; color: #64748b; }
        .src-note a { color: inherit; text-decoration: underline; text-underline-offset: 3px; }
        .src-note a:hover { color: #33556b; }
        @media (prefers-color-scheme: dark) {
            html:not([data-theme="light"]) .src-note a:hover { color: #b08a4a; }
            html:not([data-theme="light"]) .src-note { color: #94a3b8; }
        }
        html[data-theme="dark"] .src-note { color: #94a3b8; }
        html[data-theme="dark"] .src-note a:hover { color: #b08a4a; }
        @media (max-width: 640px) {
            .header-title { font-size: 1.32rem; gap: 8px; }
            .header-title svg { width: 24px; height: 24px; flex: none; }
            .header-subtitle { font-size: .92rem; }
            .page-header .back-link { padding: 7px 14px; font-size: 14px; }
            .chapter-grid { grid-template-columns: 1fr; }
        }
"""


def load_index_style():
    src = (ROOT / "maoxuan" / "index.html").read_text(encoding="utf-8")
    css = src[src.find("<style>") + 7: src.find("</style>")]
    for old, new in COLOR_MAP:
        css = css.replace(old, new)
    return css + EXTRA_CSS


def brief(text, limit=78):
    text = text.replace("\n", "")
    return text[:limit] + ("…" if len(text) > limit else "")


def build_index(data):
    secs = data["sections"]
    total = len(secs)
    labels = ["卷首", "引论", "第一节", "第二节", "第三节", "第四节"]
    links = "".join(
        '<a class="chapter-item" href="{slug}.html" title="{full}">'
        '<span class="ch-num">{label}</span>{nav}'
        '<span class="ch-sub">{sub}</span></a>'.format(
            slug=s["slug"], full=escape(s["title"]),
            label=labels[i] if i < len(labels) else f"第 {i} 节",
            nav=escape(s["nav_title"]), sub=escape(s["subtitle"]),
        )
        for i, s in enumerate(secs)
    )
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{BOOK} · 范文澜 全文在线阅读</title>
<meta name="description" content="范文澜 1944 年作于延安的史论，分办团练、与太平军相持、战胜太平军、保守既得成果四节，全文在线阅读。">
<meta name="keywords" content="汉奸刽子手曾国藩的一生,范文澜,曾国藩,太平天国,湘军,中国近代史,汉人小栈">
<meta property="og:title" content="{BOOK} · 范文澜">
<meta property="og:description" content="范文澜 1944 年作于延安，评述曾国藩镇压太平天国的一生，全文在线阅读。">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{DOMAIN_PATH}/">
<meta property="og:image" content="{SITE}/assets/images/og-cover.png">
<meta property="og:site_name" content="汉人小栈">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#33556b">
<link rel="canonical" href="{SITE}{DOMAIN_PATH}/">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Book",
  "name": "{BOOK}",
  "url": "{SITE}{DOMAIN_PATH}/",
  "inLanguage": "zh-Hans",
  "author": {{ "@type": "Person", "name": "范文澜" }},
  "datePublished": "1944",
  "isPartOf": {{ "@type": "WebSite", "name": "汉人小栈", "url": "{SITE}/" }},
  "numberOfPages": {total}
}}
</script>
<style>{load_index_style()}</style>
</head>
<body>
<div class="container">
<div class="header-section">
<div class="page-header">
<h1 class="header-title">
{HEAD_ICON}
<span class="ht-text">{BOOK}</span>
</h1>
<a class="back-link" href="../index.html">← 返回首页</a>
</div>
<div class="header-subtitle">范文澜 · 一九四四年作于延安 · 共 {total} 节</div>
</div>
<div class="vol-block">
<div class="vol-head"><span class="vol-title">目次</span><span class="vol-count">{total} 节</span></div>
<div class="vol-desc">范文澜以阶级分析与民族主义立场评述曾国藩的一生：办团练、与太平军相持、攻陷天京，以及战后保守既得成果、处理天津教案。原附于《中国近代史》上册书后。</div>
<div class="chapter-grid">{links}</div>
</div>
<div class="footer-count">{BOOK} · 汉人小栈 · 共 {total} 节</div>
<div class="src-note">正文据通行电子本整理，个别明显讹字已校改 · <a href="guizishouzengguofan.txt" download>下载 TXT</a></div>
</div>
<button class="top-btn" id="topBtn" onclick="window.scrollTo({{top:0,behavior:'smooth'}})" title="返回顶部">↑</button>
<script src="../gushi/gushi.js"></script>
</body>
</html>
"""


def build_page(s, prev_s, next_s, no):
    body = "".join(f"<p>{escape(p)}</p>" for p in s["paragraphs"])
    desc = brief("".join(s["paragraphs"]))
    prev_link = (
        f'<a href="{prev_s["slug"]}.html" class="prev">← 上一节</a>'
        if prev_s else '<a class="prev empty" href="#">← 上一节</a>'
    )
    next_link = (
        f'<a href="{next_s["slug"]}.html" class="next">下一节 →</a>'
        if next_s else '<a class="next empty" href="#">下一节 →</a>'
    )
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(s['nav_title'])} - {BOOK}</title>
<meta name="description" content="{escape(desc)}">
<meta name="keywords" content="汉奸刽子手曾国藩的一生,范文澜,曾国藩,太平天国,湘军,{escape(s['nav_title'])},汉人小栈">
<meta property="og:title" content="{escape(s['nav_title'])}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:type" content="article">
<meta property="og:url" content="{SITE}{DOMAIN_PATH}/{s['slug']}.html">
<meta property="og:image" content="{SITE}/assets/images/og-cover.png">
<meta property="og:site_name" content="汉人小栈">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#33556b">
<link rel="canonical" href="{SITE}{DOMAIN_PATH}/{s['slug']}.html">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../gushi/gushi.css">
</head>
<body>
<div class="container">
  <div class="article">
    <div class="top-bar">
      <a href="./" class="back-link">← 返回目录</a>
      <span class="meta">范文澜</span>
    </div>
    <h1>{escape(s['title'])}</h1>
    <div class="meta">{escape(s['subtitle'])} · 汉人小栈</div>
    <div class="article-body">
{body}
    </div>
    <div class="pager">
      {prev_link}
      {next_link}
    </div>
  </div>
</div>
<button class="top-btn" id="topBtn" onclick="window.scrollTo({{top:0,behavior:'smooth'}})" title="返回顶部">↑</button>
<script src="../gushi/gushi.js"></script>
</body>
</html>
"""


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    secs = data["sections"]
    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(build_index(data), encoding="utf-8")
    for i, s in enumerate(secs):
        prev_s = secs[i - 1] if i > 0 else None
        next_s = secs[i + 1] if i < len(secs) - 1 else None
        (OUT / f"{s['slug']}.html").write_text(
            build_page(s, prev_s, next_s, i), encoding="utf-8"
        )
    print(f"生成完成：{len(secs)} 节 + 目录页 → {OUT}")


if __name__ == "__main__":
    main()
