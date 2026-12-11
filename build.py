#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从 storyboard-prompts-9x16.md 生成分镜提示词网页 index.html。

只依赖 Python 标准库。运行：
    python3 build.py

文档是唯一的内容来源：本脚本只负责读取、拼接（通用前缀 + 本镜 + 光态 + 负面词）并生成页面。
任何一段提示词在文档里找不到都会直接报错，不会悄悄生成缺内容的页面。
"""
import json
import re
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MD = ROOT / "storyboard-prompts-9x16.md"
OUT = ROOT / "index.html"

md = MD.read_text(encoding="utf-8")


# ───────────── 读取工具 ─────────────
def quote(label):
    """取某个加粗小标题下面的引用块，返回各行文字。"""
    # 两种写法：**加粗小标题**，或「### 1.3 标题」这样的分级标题
    # 小标题的各部分按顺序出现即可（中间可有「暖光」等补充字，「·」两侧空格不统一）
    key = r"[^\n]*?".join(re.escape(part) for part in label.split(" · "))
    pattern = (r"(?:\*\*[^\n]*?" + key + r"\*\*|#{2,3} [^\n]*?" + key
               + r")\n\s*((?:> .*\n?)+)")
    hits = re.findall(pattern, md)
    if len(hits) != 1:
        raise SystemExit(f"小标题「{label}」命中 {len(hits)} 处（应为 1 处）")
    text = hits[0]
    return [line[2:].rstrip("\n") for line in text.strip().split("\n")]


def zh_en(lines):
    """引用块里带「中文：」「英文：」前缀的写法 → (zh, en)。"""
    zh = " ".join(l[3:] for l in lines if l.startswith("中文："))
    en = " ".join(l[3:] for l in lines if l.startswith("英文："))
    if not zh or not en:
        raise SystemExit("引用块缺少中文或英文：" + lines[0][:40])
    return zh.strip(), en.strip()


def table(after):
    """取某个标题之后的第一张表格 → [[单元格…], …]（不含表头与分隔行）。"""
    i = md.index(after)
    rows = []
    for line in md[i:].split("\n"):
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                rows.append(cells)
        elif rows:
            break
    if not rows:
        raise SystemExit(f"标题之后没有表格：{after}")
    return rows[1:]


def swap(text, old, new):
    """精确替换一次；找不到或出现多次都报错。"""
    if text.count(old) != 1:
        raise SystemExit(f"要替换的文字出现 {text.count(old)} 次（应为 1 次）：{old}")
    return text.replace(old, new)


# ───────────── 全局设定 ─────────────
PREFIX_ZH = quote("通用前缀 · 中文")[0]
PREFIX_EN = quote("通用前缀 · 英文")[0]
NEG_ZH = quote("通用负面词 · 中文")[0]
NEG_EN = quote("通用负面词 · 英文")[0]
FLASH_ZH = quote("闪回追加词 · 中文")[0]
FLASH_EN = quote("闪回追加词 · 英文")[0]

STATE = {}
for row in table("### 1.5 三种光"):
    STATE[row[0]] = {"zh": row[1], "en": row[2]}
if set(STATE) != {"暖光", "冷光", "熄灯"}:
    raise SystemExit("三种光的表格读出来不对：" + ", ".join(STATE))

CHARACTERS = [
    {"name": row[0].replace("**", ""), "zh": row[1], "en": row[2]}
    for row in table("### 1.6 人物定妆")
]

PALETTE = [
    {"role": row[0], "value": row[1], "use": row[2]} for row in table("### 1.1 色板")
]

# ───────────── 分镜 ─────────────
BODY = md[md.index("## 2. 分镜序列"):md.index("## 3. 交互、UI 与降级")]
CHUNKS = BODY.split("\n### 镜 ")[1:]

GLOBAL = [
    {"id": "prefix", "title": "通用前缀", "note": "每段镜头提示词的开头",
     "zh": PREFIX_ZH, "en": PREFIX_EN},
    {"id": "negative", "title": "通用负面词", "note": "每段镜头提示词的结尾",
     "zh": NEG_ZH, "en": NEG_EN},
    {"id": "flashback", "title": "闪回追加词", "note": "历史闪回插片用它代替通用前缀",
     "zh": FLASH_ZH, "en": FLASH_EN},
]


def shot_meta(chunk):
    m = re.search(r"\| 时长 / 画幅 \| (.+?) \|\n\| 机位 \| (.+?) \|", chunk)
    if not m:
        raise SystemExit("分镜缺少「时长 / 画幅」或「机位」：" + chunk.split("\n")[0])
    sound = re.search(r"\*\*声音\*\*：(.+)", chunk)
    note = re.search(r"\*\*备注\*\*：(.+)", chunk)
    if not sound or not note:
        raise SystemExit("分镜缺少「声音」或「备注」：" + chunk.split("\n")[0])
    return {"duration": m.group(1), "camera": m.group(2),
            "sound": sound.group(1).strip(), "note": note.group(1).strip()}


def quote_any(labels):
    """依次尝试几种小标题写法，取第一个找得到的。"""
    for i, label in enumerate(labels):
        try:
            return quote(label)
        except SystemExit:
            if i == len(labels) - 1:
                raise
    return None


def pair(label_part, title, kind):
    """「… · 中文」「… · 英文」各一个标题的写法。
    英文标题在文档里通常省略括号说明，所以回退到去掉括号的写法。"""
    plain = re.sub(r"（.*?）", "", label_part)
    return {"title": title, "kind": kind,
            "zh": quote_any([f"{label_part} · 中文", f"{plain} · 中文"])[0],
            "en": quote_any([f"{label_part} · 英文", f"{plain} · 英文"])[0]}


def both(label_part, title, kind):
    """中英双语的一段提示词。兼容文档里的两种写法：
    同一标题下「中文：」「英文：」分行；或「… · 中文」「… · 英文」各一个标题。"""
    plain = re.sub(r"（.*?）", "", label_part)
    for lab in (label_part, plain):
        try:
            lines = quote(lab)
        except SystemExit:
            continue
        if lines[0].startswith("中文："):
            return {"title": title, "kind": kind, **dict(zip(("zh", "en"), zh_en(lines)))}
    return pair(label_part, title, kind)


def compose(b, prefix, state=None, prefix_name="通用前缀"):
    """拼出最终提示词。state 为「暖光 / 冷光 / 熄灯」时把光态追加词接在本镜之后。"""
    out = {}
    if state == "熄灯":
        prefix, prefix_name = PREFIX_OUT, "熄灯版通用前缀"
    for lang in ("zh", "en"):
        parts = [prefix[lang], b[lang]]
        if state:
            parts.append(STATE[state][lang])
        parts.append(NEG_ZH if lang == "zh" else NEG_EN)
        out[lang] = "\n\n".join(parts)
    recipe = prefix_name + " + 本镜" + (f" + {state}追加词" if state else "") + " + 通用负面词"
    return out, recipe


def compose_motion(b, extra=None):
    """动态分镜（图生视频）：不需要场景前缀，只接负面词。"""
    out = {}
    for lang in ("zh", "en"):
        parts = [b[lang]]
        if extra:
            parts.append(extra[lang])
        parts.append(NEG_ZH if lang == "zh" else NEG_EN)
        out[lang] = "\n\n".join(parts)
    return out, "本段" + (" + 落笔语气追加词" if extra else "") + " + 通用负面词"


# 熄灯时通用前缀里的「光锥 / 浮尘」与本镜矛盾，换成一个熄灯专用的前缀
PREFIX_OUT = {
    "zh": swap(swap(PREFIX_ZH, "射灯形成斜向光锥", "主灯全部熄灭"),
               "空气中有浮尘", "没有光锥，也看不见浮尘"),
    "en": swap(swap(PREFIX_EN, "slanted spotlights forming visible cones", "all main lights switched off"),
               "floating dust", "no visible dust"),
}
PREFIX = {"zh": PREFIX_ZH, "en": PREFIX_EN}
FLASH = {"zh": FLASH_ZH, "en": FLASH_EN}
SHOTS = []

for n, chunk in enumerate(CHUNKS, start=1):
    lines = chunk.split("\n")
    title = lines[0].strip()
    meta = shot_meta(chunk)
    blocks = []

    def add(b, prefix=PREFIX, state=None, motion=False, extra=None, prefix_name="通用前缀"):
        if motion:
            final, recipe = compose_motion(b, extra)
        else:
            final, recipe = compose(b, prefix, state, prefix_name)
        blocks.append({**b, "final": final, "recipe": recipe})

    if n == 1:
        add(pair("关键帧 1-A（俯视平面）", "关键帧 1-A · 俯视平面", "keyframe"))
        add(both("动态分镜 1-B（下穿玻璃）", "动态分镜 1-B · 下穿玻璃", "motion"),
            motion=True)
    elif n == 2:
        a = pair("关键帧 2-A", "关键帧 2-A · 暖光", "keyframe")
        zh, en = a["zh"], a["en"]
        cold = {"title": "关键帧 2-B · 冷光", "kind": "keyframe",
                "zh": swap(zh, "暖金色的光斑", "冷蓝色的光斑"),
                "en": swap(en, "a warm gold pool", "a cold steel-blue pool")}
        out = {"title": "关键帧 2-C · 熄灯", "kind": "keyframe",
               "zh": swap(swap(zh,
                               "斜向射灯光锥从右上方打在画上，在深绿展墙上拖出一块暖金色的光斑。",
                               "展厅主灯全部熄灭，画前没有光锥。"),
                          "调查者的影子压在画中人的脸上，遮住半张面孔。",
                          "调查者的影子不再可见。"),
               "en": swap(swap(en,
                               "A slanted spotlight cone falls from upper right, throwing a warm gold pool on the deep green wall.",
                               "All main lights are off and no light cone falls on the painting."),
                          "The investigator's shadow falls across the face, covering half of it.",
                          "The investigator's shadow is no longer visible.")}
        add(a, state="暖光")
        add(cold, state="冷光")
        add(out, state="熄灯")
        add(both("动态分镜 2-D（三态过渡）", "动态分镜 2-D · 三态过渡", "motion"),
            motion=True)
    elif n == 6:
        a = pair("关键帧 6-A", "关键帧 6-A · 暖光", "keyframe")
        zh, en = a["zh"], a["en"]
        cold = {"title": "关键帧 6-B · 冷光", "kind": "keyframe",
                "zh": swap(zh, "暖光状态，顶灯为暖金色", "冷光状态，顶灯为冷白色")
                      + "四人的姿态略微放松，肩膀放低，视线开始避开彼此。",
                "en": swap(en, "Warm state, the overhead lamp is warm gold",
                           "Cold state, the overhead lamp is cold white")
                      + " The four figures are slightly more relaxed, shoulders lower, "
                        "eyes beginning to avoid one another."}
        out = {"title": "关键帧 6-C · 熄灯", "kind": "keyframe",
               "zh": swap(swap(zh,
                               "暖光状态，顶灯为暖金色，把每个人的影子拉得很长，投在石材地面上相互交叉。",
                               "顶灯熄灭，只剩远处安全出口的一点绿光。"),
                          "只有调查者的右手和落在地面的长影",
                          "只有调查者的右手"),
               "en": swap(swap(en,
                               "Warm state, the overhead lamp is warm gold, stretching everyone's shadow long across the stone floor, shadows crossing one another.",
                               "The overhead lamp is out, only a distant green exit glow remains."),
                          "only the investigator's right hand and a long shadow on the floor are visible",
                          "only the investigator's right hand is visible")}
        add(a, state="暖光")
        add(cold, state="冷光")
        add(out, state="熄灯")
        add(both("动态分镜 6-D（环绕）", "动态分镜 6-D · 环绕", "motion"), motion=True)
    elif n == 8:
        for row in table("| 编号 | 内容 |") + table("| 编号 | 物件 |"):
            first = row[0].strip("*")
            add({"title": f"关键帧 {first} · {row[1]}", "kind": "keyframe",
                 "zh": row[2], "en": row[3]}, prefix=FLASH, prefix_name="闪回追加词")
        add(both("动态分镜（五段通用）", "动态分镜 · 五段通用", "motion"), motion=True)
    elif n == 9:
        add(pair("关键帧 9-A", "关键帧 9-A · 落笔前", "keyframe"))
        motion9 = both("动态分镜 9-B（笔尖落下）", "动态分镜 9-B · 笔尖落下", "motion")
        add(motion9, motion=True)
        for row in table("| 结局 | 落笔语气 |"):
            add({"title": f"落笔语气 · {row[0].strip('*')}（{row[1]}）", "kind": "motion",
                 "zh": motion9["zh"], "en": motion9["en"]},
                motion=True, extra={"zh": row[2], "en": row[3]})
    else:
        num = {3: "3", 4: "4", 5: "5", 7: "7", 10: "10"}[n]
        add(pair(f"关键帧 {num}-A", f"关键帧 {num}-A", "keyframe"))
        lab = {3: "3-B（贴近雪花屏）", 4: "4-B", 5: "5-B", 7: "7-B", 10: "10-B（回到平面图）"}[n]
        add(both(f"动态分镜 {lab}", f"动态分镜 {lab.split('（')[0]}", "motion"), motion=True)

    SHOTS.append({"n": n, "title": title, **meta, "blocks": blocks})

if len(SHOTS) != 10:
    raise SystemExit(f"应有 10 个分镜，读到了 {len(SHOTS)} 个")
total_blocks = sum(len(s["blocks"]) for s in SHOTS)

ASSETS = [
    {"use": row[0], "asset": row[1], "license": row[2]}
    for row in table("## 4. 素材、授权与合规")
]

DATA = {
    "title": "今晚玻璃还在，但信任碎了 · 竖屏分镜提示词集",
    "workUrl": "https://lee-yu-lo.github.io/tonight-the-glass-holds-opt/",
    "global": GLOBAL,
    "states": STATE,
    "characters": CHARACTERS,
    "palette": PALETTE,
    "shots": SHOTS,
    "assets": ASSETS,
    "counts": {"shots": len(SHOTS), "blocks": total_blocks},
}

# ───────────── 页面 ─────────────
TEMPLATE = r"""<!doctype html>
<html lang="zh-CN" data-light="暖光">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>__TITLE__</title>
<meta name="description" content="《今晚玻璃还在，但信任碎了》竖屏分镜提示词集：10 个分镜、三种光态、中英双语，一键复制拼好的完整提示词。">
<meta name="robots" content="index,follow">
<meta property="og:title" content="__TITLE__">
<meta property="og:description" content="10 个分镜 · 三种光态 · 中英双语 · 一键复制完整提示词">
<meta property="og:type" content="website">
<link rel="icon" href="data:,">
<style>
:root{
  --bg:#07080a; --bg2:#0d1014;
  --panel:rgba(19,23,29,.72); --panel2:rgba(26,31,38,.86);
  --ink:#e7e2d7; --ink2:#a6a094; --dim:#6d695f;
  --gold:#c9a25e; --gold2:#8a7140; --line:rgba(201,162,94,.18);
  --glass:rgba(176,206,232,.10);
  --acc:#e0b877; --acc-soft:rgba(224,184,119,.14); --acc-line:rgba(224,184,119,.45);
  --serif:"Songti SC","STSong","Source Han Serif SC","Noto Serif CJK SC","SimSun",Georgia,serif;
  --sans:"PingFang SC","Hiragino Sans GB","Microsoft YaHei",system-ui,-apple-system,sans-serif;
  --r:4px; --s:4px;
}
html[data-light="冷光"]{ --acc:#8bb2d2; --acc-soft:rgba(139,178,210,.14); --acc-line:rgba(139,178,210,.5) }
html[data-light="熄灯"]{ --acc:#8892a0; --acc-soft:rgba(136,146,160,.12); --acc-line:rgba(136,146,160,.45); --panel:rgba(12,14,17,.8) }
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:72px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:15px;line-height:1.75;
  -webkit-font-smoothing:antialiased}
a{color:var(--acc)}
button{font-family:inherit}

/* 顶部 */
header{position:sticky;top:0;z-index:20;background:rgba(7,8,10,.9);backdrop-filter:blur(10px);
  border-bottom:1px solid var(--line)}
.hd{max-width:1120px;margin:0 auto;padding:12px 20px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.brand{font-family:var(--serif);font-size:17px;letter-spacing:.04em;color:var(--gold);text-decoration:none}
.brand small{display:block;font-family:var(--sans);font-size:11px;letter-spacing:.24em;color:var(--dim)}
.lights{margin-left:auto;display:flex;border:1px solid var(--line);border-radius:22px;padding:3px;gap:2px}
.lights button{border:0;background:none;color:var(--ink2);font-size:12.5px;letter-spacing:.08em;padding:5px 12px;
  border-radius:18px;cursor:pointer;transition:background .25s,color .25s}
.lights button[aria-pressed="true"]{background:var(--acc-soft);color:var(--acc);box-shadow:inset 0 0 0 1px var(--acc-line)}
.lights button:focus-visible,.btn:focus-visible,.chip:focus-visible{outline:2px solid var(--acc);outline-offset:2px}

/* 开场 */
.hero{max-width:1120px;margin:0 auto;padding:48px 20px 32px;display:grid;grid-template-columns:1.5fr 1fr;gap:32px;align-items:end}
.hero h1{font-family:var(--serif);font-weight:600;font-size:clamp(26px,4.4vw,40px);line-height:1.3;margin:0 0 14px;
  letter-spacing:.02em}
.hero h1 em{font-style:normal;color:var(--gold)}
.hero p{margin:0;color:var(--ink2);max-width:34em}
.facts{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
.fact{border:1px solid var(--line);border-radius:var(--r);padding:12px 14px;background:var(--panel)}
.fact b{display:block;font-family:var(--serif);font-size:24px;font-weight:600;color:var(--acc);line-height:1.2}
.fact span{font-size:12px;color:var(--ink2);letter-spacing:.06em}

/* 主体 */
.wrap{max-width:1120px;margin:0 auto;padding:0 20px 64px;display:grid;grid-template-columns:168px 1fr;gap:32px}
nav.toc{position:sticky;top:76px;align-self:start;display:flex;flex-direction:column;gap:2px}
nav.toc a{color:var(--ink2);text-decoration:none;font-size:13px;padding:6px 10px;border-left:2px solid transparent;
  border-radius:0 var(--r) var(--r) 0;transition:color .2s,border-color .2s,background .2s;white-space:nowrap}
nav.toc a:hover{color:var(--ink)}
nav.toc a.on{color:var(--acc);border-left-color:var(--acc);background:var(--acc-soft)}
nav.toc .k{font-size:11px;letter-spacing:.22em;color:var(--dim);padding:0 10px 8px}

/* 全局设定 */
details.g{border:1px solid var(--line);border-radius:var(--r);background:var(--panel);margin-bottom:28px}
details.g>summary{cursor:pointer;padding:14px 18px;font-family:var(--serif);font-size:16px;color:var(--gold);
  list-style:none;display:flex;justify-content:space-between;align-items:center}
details.g>summary::-webkit-details-marker{display:none}
details.g>summary::after{content:"展开";font-family:var(--sans);font-size:12px;color:var(--dim)}
details.g[open]>summary::after{content:"收起"}
details.g .inner{padding:0 18px 18px;border-top:1px solid var(--line)}
h3.sub{font-family:var(--serif);font-weight:600;font-size:14px;letter-spacing:.08em;color:var(--ink2);margin:20px 0 8px}
.sw{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.sw .st{border:1px solid var(--line);border-radius:var(--r);padding:10px 12px;background:var(--bg2);font-size:13px;color:var(--ink2)}
.sw .st b{display:block;color:var(--ink);font-family:var(--serif);letter-spacing:.1em;margin-bottom:4px}
.sw .st[data-k="暖光"] b{color:#e0b877}.sw .st[data-k="冷光"] b{color:#8bb2d2}.sw .st[data-k="熄灯"] b{color:#8892a0}
table{width:100%;table-layout:fixed;border-collapse:collapse;font-size:13px}
td,th{overflow-wrap:anywhere}
td:first-child{width:24%}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-weight:600;color:var(--dim);font-size:12px;letter-spacing:.08em}
td:first-child{color:var(--gold);font-family:var(--serif)}
.chip{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:7px;vertical-align:-1px;border:1px solid rgba(255,255,255,.18)}

/* 分镜 */
.shot{border:1px solid var(--line);border-radius:var(--r);background:var(--panel);margin-bottom:22px;overflow:hidden}
.shot>.hd2{padding:18px 20px 14px;border-bottom:1px solid var(--line);background:var(--panel2)}
.shot>.hd2 .no{font-family:var(--serif);color:var(--gold);font-size:13px;letter-spacing:.26em}
.shot>.hd2 h2{font-family:var(--serif);font-weight:600;font-size:22px;margin:4px 0 10px;letter-spacing:.02em}
.meta{display:flex;flex-wrap:wrap;gap:8px 22px;font-size:12.5px;color:var(--ink2)}
.meta b{color:var(--dim);font-weight:400;letter-spacing:.08em;margin-right:5px}
.blk{padding:16px 20px;border-bottom:1px solid var(--line)}
.blk:last-of-type{border-bottom:0}
.blk .bt{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin-bottom:8px}
.blk .bt h3{font-family:var(--serif);font-weight:600;font-size:16px;margin:0;color:var(--ink)}
.blk .bt .recipe{font-size:11.5px;color:var(--dim);letter-spacing:.04em}
.tag{font-size:11px;letter-spacing:.12em;padding:2px 8px;border-radius:10px;border:1px solid var(--acc-line);color:var(--acc)}
.tag.mv{border-color:rgba(180,190,200,.35);color:var(--ink2)}
.txt{background:var(--bg2);border-left:2px solid var(--acc-line);padding:12px 14px;border-radius:0 var(--r) var(--r) 0;
  font-size:14px;line-height:1.85;color:var(--ink);white-space:pre-wrap;word-break:break-word}
.txt.en{font-size:13.5px;line-height:1.7;color:var(--ink2)}
.ops{display:flex;gap:8px;margin:8px 0 14px;flex-wrap:wrap}
.btn{border:1px solid var(--acc-line);background:var(--acc-soft);color:var(--acc);font-size:12.5px;letter-spacing:.06em;
  padding:6px 13px;border-radius:18px;cursor:pointer;transition:background .2s,color .2s}
.btn:hover{background:rgba(201,162,94,.28)}
.btn.ok{background:var(--acc);color:#07080a;border-color:var(--acc)}
.btn.bad{background:rgba(180,82,63,.22);color:#d98978;border-color:rgba(180,82,63,.5)}
.btn.ghost{background:none;border-color:var(--line);color:var(--ink2)}
.btn.ghost:hover{color:var(--ink);background:rgba(255,255,255,.04)}
.lang{font-size:11px;letter-spacing:.2em;color:var(--dim);margin:0 0 5px}
.sn{display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:14px 20px;border-top:1px solid var(--line);background:rgba(0,0,0,.18)}
.sn p{margin:0;font-size:13px;color:var(--ink2)}
.sn b{display:block;font-size:11px;letter-spacing:.22em;color:var(--dim);font-weight:400;margin-bottom:3px}

/* 授权与规则 */
section.more{border-top:1px solid var(--line);padding-top:28px;margin-top:12px}
section.more h2{font-family:var(--serif);font-weight:600;font-size:20px;margin:0 0 12px;color:var(--gold)}
ul.rules{margin:0;padding-left:18px;color:var(--ink2);font-size:13.5px}
ul.rules li{margin-bottom:6px}
footer{border-top:1px solid var(--line);color:var(--dim);font-size:12.5px}
footer .in{max-width:1120px;margin:0 auto;padding:20px}

#toast{position:fixed;left:50%;bottom:26px;transform:translate(-50%,14px);background:var(--panel2);color:var(--ink);
  border:1px solid var(--acc-line);padding:9px 18px;border-radius:22px;font-size:13px;opacity:0;pointer-events:none;
  transition:opacity .25s,transform .25s;z-index:50}
#toast.on{opacity:1;transform:translate(-50%,0)}

/* 手机竖屏为主 */
@media (max-width:860px){
  .hero{grid-template-columns:1fr;padding:36px 18px 24px;gap:22px}
  .wrap{grid-template-columns:1fr;padding:0 14px 48px;gap:18px}
  .wrap>*{min-width:0}   /* 目录是一排可横向滑动的标签，不能让它撑宽整列 */
  nav.toc{position:static;flex-direction:row;overflow-x:auto;gap:6px;padding:0 0 6px;min-width:0;scrollbar-width:none}
  nav.toc::-webkit-scrollbar{display:none}
  nav.toc .k{display:none}
  nav.toc a{border:1px solid var(--line);border-radius:16px;padding:5px 12px;font-size:12.5px;white-space:nowrap}
  nav.toc a.on{border-color:var(--acc-line)}
  .sn,.sw{grid-template-columns:1fr}
  .blk{padding:14px}
  .shot>.hd2{padding:16px 14px 12px}
}
</style>
</head>
<body>
<header>
  <div class="hd">
    <a class="brand" href="#top">今晚玻璃还在，但信任碎了<small>竖屏分镜提示词集</small></a>
    <div class="lights" role="group" aria-label="页面光态">
      <button type="button" data-l="暖光" aria-pressed="true">暖光</button>
      <button type="button" data-l="冷光" aria-pressed="false">冷光</button>
      <button type="button" data-l="熄灯" aria-pressed="false">熄灯</button>
    </div>
  </div>
</header>

<main id="top">
  <section class="hero">
    <div>
      <h1>十个分镜，三种光，<br><em>一套可以直接复制的提示词</em>。</h1>
      <p>依据互动叙事装置《今晚玻璃还在，但信任碎了》的平面叙事与美术效果整理，用于博物馆舞美的分镜关键帧与动态分镜。每段提示词都已按「通用前缀 + 本镜 + 光态 + 负面词」拼好，复制即可使用。</p>
      <p style="margin-top:12px"><a href="__WORKURL__" target="_blank" rel="noopener">打开原作品 ↗</a></p>
    </div>
    <div class="facts">
      <div class="fact"><b>__NSHOTS__</b><span>分镜序列</span></div>
      <div class="fact"><b>__NBLOCKS__</b><span>提示词段落</span></div>
      <div class="fact"><b>3</b><span>光态：暖 · 冷 · 熄</span></div>
      <div class="fact"><b>中 / EN</b><span>每段双语</span></div>
    </div>
  </section>

  <div class="wrap">
    <nav class="toc" aria-label="分镜目录"><span class="k">分 镜</span>__TOC__</nav>
    <div>
      <details class="g" open>
        <summary>全局设定 · 拼接规则与色板</summary>
        <div class="inner">
          <h3 class="sub">怎么拼</h3>
          <p class="rules-p" style="color:var(--ink2);font-size:13.5px;margin:0 0 6px">
            关键帧 = 通用前缀 + 本镜 + （光态追加词）+ 通用负面词。<br>
            动态分镜 = 本段 + （落笔语气追加词）+ 通用负面词，用于图生视频。<br>
            历史闪回 = 闪回追加词 + 本镜 + 通用负面词，不接通用前缀。</p>
          <p style="color:var(--dim);font-size:12.5px;margin:0 0 4px">界面、字幕、刻度不交给生成模型，后期叠加。名画与档案影像用公有领域原件垫图。</p>
          <div id="gblocks"></div>
          <h3 class="sub">三种光</h3>
          <div class="sw">
            <div class="st" data-k="暖光"><b>暖光 2700K</b>__S_WARM__</div>
            <div class="st" data-k="冷光"><b>冷光 5600K</b>__S_COLD__</div>
            <div class="st" data-k="熄灯"><b>熄灯</b>__S_OUT__</div>
          </div>
          <h3 class="sub">色板（取自作品源码）</h3>
          <table><thead><tr><th>角色</th><th>色值</th><th>在画面里的位置</th></tr></thead><tbody>__PALETTE__</tbody></table>
          <h3 class="sub">人物定妆 · 含该人物的镜头整段带入</h3>
          <table><thead><tr><th>人物</th><th>中文</th><th>English</th></tr></thead><tbody>__CHARS__</tbody></table>
        </div>
      </details>
      <div id="shots"></div>
      <section class="more">
        <h2>素材与授权</h2>
        <table><thead><tr><th>用途</th><th>素材</th><th>授权</th></tr></thead><tbody>__ASSETS__</tbody></table>
        <h2 style="margin-top:26px">硬性约束</h2>
        <ul class="rules">
          <li>含 SA、NC、ND 条款的素材一律不用。</li>
          <li>亨利、马库斯、伊利亚、艾达四人均为虚构人物，立绘标注「AI 生成影像，不指涉真实个人」。</li>
          <li>5.4 cm 是本作虚构的信任刻度，不在画面里标为真实防弹玻璃厚度；真实厚度约 2 cm 只在说明文字中出现。</li>
          <li>历史闪回只用公有领域原件，不用生成模型重画；不把虚构档案当作史实。</li>
        </ul>
      </section>
    </div>
  </div>
</main>

<footer><div class="in">
  <a href="storyboard-prompts-9x16.md" target="_blank" rel="noopener">纯文本版提示词 ↗</a> ·
  <button type="button" class="btn ghost" id="dl">下载全部提示词（JSON）</button> ·
  <span>内容整理自公开上线的互动叙事装置，仅含文字提示词。</span>
</div></footer>
<div id="toast" role="status" aria-live="polite"></div>

<script id="data" type="application/json">__DATA__</script>
<script>__SCRIPT__</script>
</body>
</html>
"""

# 去掉草稿里写乱的两段，换成一份干净的渲染脚本
SCRIPT = r"""
(function(){
  var D=JSON.parse(document.getElementById('data').textContent);
  function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
  var toast=document.getElementById('toast'),tt;
  function say(msg){toast.textContent=msg;toast.classList.add('on');clearTimeout(tt);tt=setTimeout(function(){toast.classList.remove('on')},1900)}
  function done(btn){btn.classList.add('ok');btn.textContent='已复制';setTimeout(function(){btn.classList.remove('ok');btn.textContent=btn.dataset.label},1700)}
  function fail(btn){btn.classList.add('bad');btn.textContent='请手动选择文字';setTimeout(function(){btn.classList.remove('bad');btn.textContent=btn.dataset.label},2600)}
  function copy(text,btn,label){
    function ok(){done(btn);say('已复制：'+label)}
    function fallback(){
      var ta=document.createElement('textarea');ta.value=text;ta.style.cssText='position:fixed;left:-9999px;top:0';
      document.body.appendChild(ta);ta.select();var ok=false;try{ok=document.execCommand('copy')}catch(e){}
      document.body.removeChild(ta);ok?ok():fail(btn);
    }
    if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(text).then(ok,fallback)}else{fallback()}
  }
  function makeOps(getText,label){
    var o=el('div','ops');
    var full=el('button','btn');full.type='button';full.dataset.label='复制完整提示词';full.textContent=full.dataset.label;
    full.addEventListener('click',function(){copy(getText(false),full,label)});
    var raw=el('button','btn ghost');raw.type='button';raw.dataset.label='仅本段';raw.textContent=raw.dataset.label;
    raw.addEventListener('click',function(){copy(getText(true),raw,label)});
    o.appendChild(full);o.appendChild(raw);return o;
  }

  /* 全局设定三段 */
  var g=document.getElementById('gblocks');
  D.global.forEach(function(b){
    var box=el('div','blk');box.style.padding='12px 0';box.style.borderBottom='0';
    var t=el('div','bt');var h=el('h3',null,b.title);h.style.fontSize='15px';t.appendChild(h);
    t.appendChild(el('span','recipe',b.note));box.appendChild(t);
    ['zh','en'].forEach(function(l){
      box.appendChild(el('p','lang',l==='zh'?'中 文':'ENGLISH'));
      box.appendChild(el('div','txt'+(l==='en'?' en':''),b[l]));
      var o=makeOps(function(){return b[l]},b.title);
      o.querySelector('.btn').classList.add('ghost');o.querySelector('.btn').dataset.label='复制';o.querySelector('.btn').textContent='复制';
      box.appendChild(o);
    });
    g.appendChild(box);
  });

  /* 分镜 */
  var root=document.getElementById('shots');
  D.shots.forEach(function(s){
    var sec=el('section','shot');sec.id='shot-'+s.n;
    var hd=el('div','hd2');
    hd.appendChild(el('div','no','镜 '+('0'+s.n).slice(-2)));
    hd.appendChild(el('h2',null,s.title.replace(/^\d+ · /,'')));
    var m=el('div','meta');
    [['时长 / 画幅',s.duration],['机位',s.camera]].forEach(function(kv){
      var d=el('span');d.appendChild(el('b',null,kv[0]));d.appendChild(document.createTextNode(kv[1]));m.appendChild(d);
    });
    hd.appendChild(m);sec.appendChild(hd);
    s.blocks.forEach(function(b){
      var box=el('div','blk');
      var t=el('div','bt');
      t.appendChild(el('h3',null,b.title));
      t.appendChild(el('span','tag'+(b.kind==='motion'?' mv':''),b.kind==='motion'?'动态分镜':'关键帧'));
      t.appendChild(el('span','recipe',b.recipe));
      box.appendChild(t);
      ['zh','en'].forEach(function(l){
        box.appendChild(el('p','lang',l==='zh'?'中 文':'ENGLISH'));
        box.appendChild(el('div','txt'+(l==='en'?' en':''),b[l]));
        box.appendChild(makeOps(function(raw){return raw?b[l]:b.final[l]},b.title));
      });
      sec.appendChild(box);
    });
    var sn=el('div','sn');
    [['声 音',s.sound],['分镜备注',s.note]].forEach(function(kv){
      var p=el('p');p.appendChild(el('b',null,kv[0]));p.appendChild(document.createTextNode(kv[1]));sn.appendChild(p);
    });
    sec.appendChild(sn);root.appendChild(sec);
  });

  /* 目录 */
  var nv=document.querySelector('nav.toc');
  D.shots.forEach(function(s){
    var a=el('a');a.href='#shot-'+s.n;a.textContent=s.title.replace(/^\d+ · /,'').replace(/（.*$/,'');
    nv.appendChild(a);
  });

  /* 光态切换：只改页面配色 */
  document.querySelectorAll('.lights button').forEach(function(b){
    b.addEventListener('click',function(){
      document.querySelectorAll('.lights button').forEach(function(x){x.setAttribute('aria-pressed','false')});
      b.setAttribute('aria-pressed','true');document.documentElement.dataset.light=b.dataset.l;
    });
  });
  /* 目录高亮 */
  var links={};document.querySelectorAll('nav.toc a').forEach(function(a){links[a.hash]=a});
  function mark(id){Object.keys(links).forEach(function(k){links[k].classList.toggle('on',k==='#'+id)})}
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)mark(e.target.id)})},
      {rootMargin:'-15% 0px -70% 0px'});
    document.querySelectorAll('.shot').forEach(function(s){io.observe(s)});
  }else{mark('shot-1')}
  /* 下载 JSON */
  document.getElementById('dl').addEventListener('click',function(){
    var blob=new Blob([JSON.stringify(D,null,2)],{type:'application/json'});
    var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='storyboard-prompts-9x16.json';
    document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},400);say('已下载 JSON');
  });
})();
"""


def table_rows(rows, cells):
    out = []
    for row in rows:
        out.append("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in cells(row)) + "</tr>")
    return "\n".join(out)


def palette_row(r):
    chip = f'<span class="chip" style="background:{r["value"] if r["value"].startswith("#") else "#b0cee8"}"></span>'
    return [r["role"], chip + "<code>" + html.escape(r["value"]) + "</code>", r["use"]]


page = TEMPLATE

data_json = json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/")
reps = {
    "__TITLE__": html.escape(DATA["title"]),
    "__WORKURL__": DATA["workUrl"],
    "__NSHOTS__": str(DATA["counts"]["shots"]),
    "__NBLOCKS__": str(DATA["counts"]["blocks"]),
    "__S_WARM__": html.escape(STATE["暖光"]["zh"]),
    "__S_COLD__": html.escape(STATE["冷光"]["zh"]),
    "__S_OUT__": html.escape(STATE["熄灯"]["zh"]),
    "__PALETTE__": table_rows(PALETTE, palette_row),
    "__CHARS__": table_rows(CHARACTERS, lambda r: [r["name"], r["zh"], r["en"]]),
    "__ASSETS__": table_rows(ASSETS, lambda r: [r["use"], r["asset"], r["license"]]),
    "__TOC__": "",
    "__SCRIPT__": SCRIPT,
    "__DATA__": data_json,
}
for k, v in reps.items():
    if k not in page:
        raise SystemExit(f"模板里缺少占位符：{k}")
    page = page.replace(k, v)
if re.search(r"__[A-Z_]+__", page):
    raise SystemExit("还有占位符没替换：" + str(re.findall(r"__[A-Z_]+__", page)))

OUT.write_text(page, encoding="utf-8")
(ROOT / "storyboard-prompts-9x16.json").write_text(
    json.dumps(DATA, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"已生成 {OUT.name}（{len(page):,} 字节）：{len(SHOTS)} 个分镜，{total_blocks} 段提示词")
for s in SHOTS:
    print(f"  镜 {s['n']:>2}  {s['title'][:14]:<16s} {len(s['blocks'])} 段")
