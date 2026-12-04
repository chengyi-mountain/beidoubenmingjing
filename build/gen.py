# -*- coding: utf-8 -*-
"""北斗经晨课：四个成品的 HTML 生成器"""
import os
import conv
from content import *

OUT = "/home/user/Doubao/chats/38458350635791106/build/html"
os.makedirs(OUT, exist_ok=True)

SERIF = '"Noto Serif CJK TC","Noto Serif CJK SC","Droid Sans Fallback",serif'
SANS = '"Noto Sans CJK SC","Droid Sans Fallback",sans-serif'
INK = "#1b1b1b"
RED = "#7c2b2b"
PAPER = "#fdfbf5"
LINE = "#cdc3ae"

E24_S = "；".join(f"大圣北斗七元君，能解{k}厄" for k in E24) + "。"
E24_T = conv.tr(E24_S)

STARS_T = "；".join(f"{n}（{a}生人屬之）" for n, a in STARS) + "；" + "；".join(n for n, a in TAIS) + "。"

HEAD = f"""<meta charset="utf-8">
<style>
*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
html,body{{margin:0;padding:0;background:{PAPER};color:{INK};font-family:{SERIF};}}
@page{{size:A4;margin:0}}
.page{{width:210mm;height:297mm;padding:13mm 13mm 11mm;background:{PAPER};position:relative;
  page-break-after:always;overflow:hidden;}}
.page:last-child{{page-break-after:auto}}
</style>"""

# ─────────────────────────────────────────── 一、A4 正面：次第与记录
def front():
    steps = [
        ("一", "淨手立壇", "舖壇布（60×60 素布），取淨水一杯，面北三揖", "3"),
        ("二", "三淨呪", "淨口、淨身、淨心，各三遍", "2"),
        ("三", "開經讚", "一遍", "1"),
        ("四", "啟請", "簡啟請一遍，北斗延生寶誥一遍", "4"),
        ("五", "開經偈", "一遍", "1"),
        ("六", "誦正文", "「爾時」至「信受奉行」，一遍，不趕", "10"),
        ("七", "北斗呪", "七遍（緊日三遍）", "3"),
        ("八", "稱尊號", "文曲紐星君，二十一遍（緊日七遍）", "2"),
        ("九", "懺悔發願", "至心懺悔，稟明所求，不求非分", "2"),
        ("十", "迴向", "一遍", "1"),
        ("十一", "三禮", "三揖", "1"),
        ("十二", "收壇", "水倒淨處，布疊起，杯扣放", "1"),
    ]
    rows = "".join(
        f"<tr><td class='no'>{a}</td><td class='nm'>{b}</td><td class='do'>{c}</td>"
        f"<td class='tm'>{d}′</td><td class='ck'>□</td></tr>"
        for a, b, c, d in steps)

    cells = "".join(
        f"<div class='cell'><span>{i}</span></div>" for i in range(1, 50))

    tips = [
        ("壇", "一塊 60×60 素布鋪開即壇，收起即常。布在，方寸之地就不許放雜物。"),
        ("水", "素白瓷杯一只，專供專用；自來水一杯，誦畢倒淨處，不飲。此即「酌水獻花」。"),
        ("香", "暫不焚香，以水代香。萬不可用電子香、香薰、假花——有形無實，不如沒有。"),
        ("向", "面北。陽台朝南則在欄內面北，方位不必死守，方向感要立住。"),
        ("聲", "用半聲：低而清。耳語傷氣、字音易糊，反失儀。"),
        ("收", "水倒、布疊、杯扣——這個「收」就是送神歸位，莫誦畢即走。"),
    ]
    tips_html = "".join(
        f"<li><b>{k}</b><span>{v}</span></li>" for k, v in tips)

    return f"""<html><head>{HEAD}<style>
.hd{{border-bottom:0.9mm solid {RED};padding-bottom:3mm;margin-bottom:4mm}}
.kicker{{font-family:{SANS};font-size:8pt;letter-spacing:1.2pt;color:#8a7c60}}
h1{{font-size:23pt;margin:1.5mm 0 1mm;letter-spacing:1.6pt;color:{INK};font-weight:600}}
.sub{{font-family:{SANS};font-size:8.5pt;color:#5b5344;letter-spacing:0.4pt}}
.meta{{display:flex;gap:0;margin:0 0 4mm;border:0.25mm solid {LINE};}}
.meta div{{flex:1;padding:2mm 3mm;border-right:0.25mm solid {LINE}}}
.meta div:last-child{{border-right:0}}
.meta .k{{font-family:{SANS};font-size:7pt;color:#8a7c60;letter-spacing:0.6pt}}
.meta .v{{font-size:10pt;margin-top:0.6mm}}
table{{width:100%;border-collapse:collapse;font-family:{SANS};}}
th{{font-size:7.5pt;font-weight:400;color:#6b6150;letter-spacing:0.8pt;text-align:left;
  border-bottom:0.25mm solid {LINE};padding:1.2mm 1.4mm}}
td{{font-size:9pt;padding:1.55mm 1.4mm;border-bottom:0.15mm dotted #ddd4c0;vertical-align:middle}}
td.no{{width:10mm;color:{RED};font-family:{SERIF};font-size:9pt;white-space:nowrap}}
td.nm{{width:25mm;font-family:{SERIF};font-size:10pt;letter-spacing:0.5pt}}
td.do{{}}
td.tm{{width:11mm;text-align:center;color:#7a7360;font-size:8pt}}
td.ck{{width:8mm;text-align:center;font-size:11pt;color:#9a8f78}}
.two{{display:flex;gap:6mm;margin-top:5mm}}
.rec{{width:62mm;flex:none}}
.h5{{font-family:{SANS};font-size:8pt;letter-spacing:1pt;color:{RED};margin:0 0 2mm;
  border-left:0.8mm solid {RED};padding-left:2mm}}
.grid{{display:grid;grid-template-columns:repeat(7,1fr);gap:0.8mm}}
.cell{{height:7.4mm;border:0.15mm solid #d8cfba;display:flex;align-items:flex-end;
  justify-content:flex-end;padding:1mm}}
.cell span{{font-family:{SANS};font-size:5.5pt;color:#b3a98f}}
.side{{flex:1}}
ul{{list-style:none;margin:0;padding:0}}
ul li{{font-family:{SANS};font-size:8.3pt;line-height:1.5;margin-bottom:1.6mm;display:flex}}
ul li b{{font-family:{SERIF};font-size:10pt;color:{RED};width:7mm;flex:none;font-weight:400}}
ul li span{{}}
.warn{{margin-top:4mm;border:0.25mm solid #b8a98a;padding:2.5mm 3mm;font-family:{SANS};font-size:8pt;line-height:1.55}}
.warn b{{color:{RED};font-weight:400}}
.pn{{position:absolute;bottom:4mm;left:0;right:0;text-align:center;font-family:{SANS};
  font-size:7pt;color:#9a8f78;letter-spacing:1pt}}
</style></head><body><div class="page">
<div class="hd">
  <div class="kicker">北 斗 經 · 晨 課 · 心 壇 本</div>
  <h1>太上玄靈北斗本命延生真經</h1>
  <div class="sub">每日晨課十二段 · 約三十分 · 不需壇場、不需法器</div>
</div>
<div class="meta">
  <div><div class="k">本 命 星 君</div><div class="v">北斗第四玄冥文曲紐星君</div></div>
  <div><div class="k">本 命 日</div><div class="v">農曆四月初七（乙酉年生）</div></div>
  <div><div class="k">壇 位</div><div class="v">陽台面北 · 一杯淨水</div></div>
</div>
<table><thead><tr><th>次</th><th>段</th><th>做什麼</th><th>時</th><th>勾</th></tr></thead>
<tbody>{rows}</tbody></table>
<div class="two">
  <div class="rec">
    <div class="h5">四十九日</div>
    <div class="grid">{cells}</div>
    <div style="font-family:{SANS};font-size:6.5pt;color:#8a7c60;margin-top:1.5mm">每格記一日：達成為黑點，缺課不塗，照實記。</div>
  </div>
  <div class="side">
    <div class="h5">心壇六要</div>
    <ul>{tips_html}</ul>
  </div>
</div>
<div class="warn">
<b>忌　避</b>　六戊日（戊子、戊寅、戊辰、戊午、戊申、戊戌）道門通例不焚香誦經；喪穢未除、酒後、大怒大悲、齋戒未淨，皆不誦。
　<b>緊　日</b>　只減呪與尊號遍數，正文一遍不減。
　<b>敬　經</b>　經本不置穢處、不臥誦、不輕示人。
</div>
<div class="pn">正面 · 次第與記錄　｜　反面起 · 經文全文　共三頁</div>
</div></body></html>"""

# ─────────────────────────────────────────── 二、A4 背面：经文竖排
def sec(t, mark=""):
    m = f"<em>{mark}</em>" if mark else ""
    return f"<p class='sec'>{t}{m}</p>"

def para(t):
    t = t.replace("〔諱〕", "<span class='qw'>〔諱〕</span>")
    return f"<p class='p'>{t}</p>"

def jing():
    blocks = []
    blocks.append("<p class='title'>太上玄靈北斗本命延生真經</p>")
    blocks.append("<p class='note'>底本：《正統道藏》洞神部本文類一系（清微藏書閣本）；異文見末頁校記。凡【】內小字為今人所注，非經本原有。</p>")
    blocks.append(sec("淨口神呪", "科儀通行"))
    blocks.append(para(conv.tr(JINGKOU)))
    blocks.append(sec("淨身神呪"))
    blocks.append(para(conv.tr(JINGSHEN)))
    blocks.append(sec("淨心神呪"))
    blocks.append(para(conv.tr(JINGXIN)))
    blocks.append(sec("開經讚"))
    blocks.append(para(conv.tr(KAIJING_ZAN)))
    blocks.append(sec("啟　請", "簡啟請·自撰"))
    blocks.append(para(conv.tr(QI_QING)))
    blocks.append(sec("北斗延生寶誥"))
    blocks.append(para(conv.tr(BAOGAO)))
    blocks.append(sec("開經偈"))
    blocks.append(para(conv.tr(KAIJING_JIE)))
    blocks.append("<p class='bigtitle'>太上玄靈北斗本命延生真經</p>")
    for p in FULL_PARAS:
        blocks.append(para(conv.tr(p)))
    blocks.append(para(E24_T))
    for p in FULL_PARAS2:
        blocks.append(para(conv.tr(p)))
    blocks.append(sec("北斗真形名號", "屬之句誦本有"))
    blocks.append("<p class='p stars'>" + STARS_T + "</p>")
    for p in FULL_PARAS3:
        blocks.append(para(conv.tr(p)))
    blocks.append(sec("家有北斗經讚"))
    blocks.append(para("".join(conv.tr(z) for z in ZAN_JIA)))
    blocks.append(para(conv.tr(FULL_END)))
    blocks.append(sec("校　記", "參校諸本"))
    blocks.append("<p class='note'>" + "".join("<span class='xi'>" + conv.tr(x) + "</span>" for x in XIAOJI) + "</p>")
    body = "\n".join(blocks)

    return f"""<html><head>{HEAD}<style>
body{{writing-mode:vertical-rl;font-size:7.05pt;letter-spacing:1.62mm;line-height:6.45mm;
  text-align:justify;padding:12mm 13mm;}}
.p{{margin:0;padding:0;}}
.title{{font-size:14pt;letter-spacing:2.2mm;margin-left:6mm;color:{RED};font-weight:600;}}
.bigtitle{{font-size:11pt;letter-spacing:1.8mm;margin-left:4mm;margin-top:2mm;color:{INK};font-weight:600;}}
.sec{{font-size:9pt;letter-spacing:1.2mm;margin-top:2.5mm;margin-left:1mm;color:{RED};font-weight:600;}}
.sec em{{font-size:5.6pt;font-style:normal;color:#8a7c60;letter-spacing:0.3mm;
  -webkit-text-emphasis:none;margin-right:1mm;}}
.note{{font-size:5.8pt;letter-spacing:0.45mm;line-height:5.2mm;color:#6b6150;margin-left:1mm;}}
.xi{{display:block;margin-left:1.6mm;}}
.qw{{color:#7c2b2b;}}
.stars{{font-size:6.75pt;letter-spacing:1.45mm;line-height:6.3mm;}}
</style></head><body>{body}</body></html>"""

# ─────────────────────────────────────────── 三、长图
def flow_png():
    steps = [
        ("一", "淨手立壇", "舖壇布、取淨水一杯、面北三揖", "3"),
        ("二", "三淨呪", "淨口、淨身、淨心，各三遍", "2"),
        ("三", "開經讚", "一遍", "1"),
        ("四", "啟請", "簡啟請＋北斗延生寶誥", "4"),
        ("五", "開經偈", "一遍", "1"),
        ("六", "誦正文", "「爾時」至「信受奉行」，一遍", "10"),
        ("七", "北斗呪", "七遍（緊日三遍）", "3"),
        ("八", "稱尊號", "文曲紐星君，二十一遍", "2"),
        ("九", "懺悔發願", "稟明所求，不求非分", "2"),
        ("十", "迴向", "一遍", "1"),
        ("十一", "三禮", "三揖", "1"),
        ("十二", "收壇", "水倒淨處、布疊起、杯扣放", "1"),
    ]
    rows = "".join(
        f"<tr><td class='no'>{a}</td><td class='nm'>{b}</td><td class='do'>{c}</td>"
        f"<td class='tm'>{d}′</td></tr>" for a, b, c, d in steps)
    return f"""<html><head>{HEAD}<style>
@page{{size:auto;margin:0}}
body{{width:1080px;background:{PAPER};padding:0;}}
.wrap{{padding:56px 54px 64px;}}
.hd{{border-bottom:6px solid {RED};padding-bottom:26px}}
.kicker{{font-family:{SANS};font-size:22px;letter-spacing:4px;color:#8a7c60}}
h1{{font-size:56px;margin:14px 0 8px;letter-spacing:4px;line-height:1.2}}
.sub{{font-family:{SANS};font-size:26px;color:#5b5344;line-height:1.5}}
.meta{{display:flex;margin:30px 0 34px;border:2px solid {LINE}}}
.meta div{{flex:1;padding:18px 20px;border-right:2px solid {LINE}}}
.meta div:last-child{{border-right:0}}
.meta .k{{font-family:{SANS};font-size:19px;color:#8a7c60;letter-spacing:2px}}
.meta .v{{font-size:30px;margin-top:8px;line-height:1.35}}
table{{width:100%;border-collapse:collapse;font-family:{SANS}}}
th{{font-size:22px;font-weight:400;color:#6b6150;letter-spacing:2px;text-align:left;
  border-bottom:2px solid {LINE};padding:12px 10px}}
td{{font-size:32px;padding:22px 10px;border-bottom:1px dotted #ddd4c0;vertical-align:middle}}
td.no{{width:96px;color:{RED};font-family:{SERIF};font-size:34px;white-space:nowrap}}
td.nm{{width:200px;font-family:{SERIF};font-size:36px;letter-spacing:2px}}
td.tm{{width:100px;text-align:right;color:#7a7360;font-size:26px}}
.sec2{{margin-top:52px}}
.h5{{font-family:{SANS};font-size:26px;letter-spacing:3px;color:{RED};margin:0 0 20px;
  border-left:8px solid {RED};padding-left:16px}}
ul{{list-style:none;margin:0;padding:0}}
ul li{{font-family:{SANS};font-size:29px;line-height:1.6;margin-bottom:18px;display:flex}}
ul li b{{font-family:{SERIF};font-size:34px;color:{RED};width:76px;flex:none;font-weight:400}}
.warn{{margin-top:44px;border:2px solid #b8a98a;padding:26px 28px;font-family:{SANS};
  font-size:26px;line-height:1.65}}
.warn b{{color:{RED};font-weight:400}}
</style></head><body><div class="wrap">
<div class="hd">
  <div class="kicker">北斗經 · 晨課</div>
  <h1>太上玄靈北斗本命延生真經</h1>
  <div class="sub">每日十二段 · 三十分 · 心壇實行</div>
</div>
<div class="meta">
  <div><div class="k">本命星君</div><div class="v">北斗第四<br>玄冥文曲紐星君</div></div>
  <div><div class="k">本命日</div><div class="v">農曆四月初七<br>乙酉年生</div></div>
</div>
<table><thead><tr><th>次</th><th>段</th><th>做什麼</th><th>時</th></tr></thead>
<tbody>{rows}</tbody></table>
<div class="sec2"><div class="h5">心壇六要</div>
<ul>
<li><b>壇</b><span>一塊 60×60 素布鋪開即壇，收起即常。</span></li>
<li><b>水</b><span>素白瓷杯一只，專供專用；誦畢倒淨處，不飲。</span></li>
<li><b>香</b><span>暫不焚香，以水代香；不用電子香、香薰、假花。</span></li>
<li><b>向</b><span>面北。方位可權，方向感要立住。</span></li>
<li><b>聲</b><span>半聲，低而清；耳語傷氣、字音易糊。</span></li>
<li><b>收</b><span>水倒、布疊、杯扣，即是送神歸位。</span></li>
</ul></div>
<div class="warn"><b>忌避</b>　六戊日不焚香誦經；喪穢未除、酒後、大怒大悲、齋戒未淨，皆不誦。<br>
<b>緊日</b>　只減呪與尊號遍數，正文一遍不減。</div>
</div></body></html>"""

# ─────────────────────────────────────────── 四、手机长图（全文，分上下）
def text_png(part=1):
    b = []
    b.append("<div class='hd'><div class='kicker'>北斗經 · 晨課</div>"
             f"<h1>太上玄靈北斗本命延生真經</h1>"
             "<div class='sub'>本命星君：北斗第四玄冥文曲紐星君　｜　農曆四月初七為本命日</div>"
             f"<div class='sub' style='font-size:24px;margin-top:10px'>經文全文（{'上' if part==1 else '下'}）· 繁體照錄</div></div>")
    if part == 1:
        for t, v, mark in [("淨口神呪", JINGKOU, "科儀通行"), ("淨身神呪", JINGSHEN, ""),
                           ("淨心神呪", JINGXIN, ""), ("開經讚", KAIJING_ZAN, ""),
                           ("啟　請", QI_QING, "簡啟請·自撰"), ("北斗延生寶誥", BAOGAO, ""),
                           ("開經偈", KAIJING_JIE, "")]:
            m = f"<em>{mark}</em>" if mark else ""
            b.append(f"<div class='sec'>{conv.tr(t)}{m}</div>")
            b.append(f"<div class='p'>{conv.tr(v)}</div>")
        b.append("<div class='bigtitle'>太上玄靈北斗本命延生真經</div>")
        for p in FULL_PARAS:
            b.append(f"<div class='p'>{conv.tr(p)}</div>")
        b.append(f"<div class='p'>{E24_T}</div>")
        for p in FULL_PARAS2:
            b.append(f"<div class='p'>{conv.tr(p)}</div>")
    else:
        b.append("<div class='sec'>北斗真形名號<em>屬之句誦本有</em></div>")
        b.append(f"<div class='p small'>{STARS_T}</div>")
        for p in FULL_PARAS3:
            b.append("<div class='p'>" + conv.tr(p).replace("〔諱〕", "<span class='qw'>〔諱〕</span>") + "</div>")
        b.append("<div class='sec'>家有北斗經讚</div>")
        b.append(f"<div class='p'>{''.join(conv.tr(z) for z in ZAN_JIA)}</div>")
        b.append(f"<div class='p'>{conv.tr(FULL_END)}</div>")
        b.append("<div class='sec'>校　記<em>參校諸本</em></div>")
        b.append("<div class='note'>" + "".join(f"<p>{conv.tr(x)}</p>" for x in XIAOJI) + "</div>")
        b.append("<div class='foot'>底本：《正統道藏》洞神部本文類一系。異文另注，不改正文。<br>"
                 "咒末七元隱諱七字，字庫缺形者以〔諱〕框代位；謄正時照經本描錄，一字不可改易。</div>")
    return f"""<html><head>{HEAD}<style>
@page{{size:auto;margin:0}}
body{{width:1080px;}}
.wrap{{padding:54px 56px 70px;}}
.hd{{border-bottom:5px solid {RED};padding-bottom:22px;margin-bottom:34px}}
.kicker{{font-family:{SANS};font-size:21px;letter-spacing:4px;color:#8a7c60}}
h1{{font-size:50px;margin:12px 0 8px;letter-spacing:3px;line-height:1.25}}
.sub{{font-family:{SANS};font-size:24px;color:#5b5344;line-height:1.5}}
.sec{{font-size:34px;letter-spacing:3px;color:{RED};font-weight:600;margin:44px 0 14px;}}
.sec em{{font-size:19px;font-style:normal;color:#8a7c60;letter-spacing:1px;margin-left:14px;}}
.bigtitle{{font-size:42px;letter-spacing:6px;margin:52px 0 18px;font-weight:600}}
.p{{font-size:34px;line-height:1.78;text-align:justify;margin:0 0 16px;}}
.p.small{{font-size:29px;line-height:1.8;}}
.qw{{color:#7c2b2b}}
.note p{{font-size:23px;line-height:1.7;color:#6b6150;margin:0 0 10px;}}
.foot{{margin-top:44px;border-top:2px solid {LINE};padding-top:20px;font-family:{SANS};
  font-size:21px;line-height:1.7;color:#8a7c60}}
</style></head><body><div class="wrap">{''.join(b)}</div></body></html>"""

# ─────────────────────────────────────────── 五、A6 随身卡
def card():
    steps = [("一","淨手立壇｜舖布·取水·面北三揖","3"),("二","三淨呪｜各三遍","2"),
             ("三","開經讚","1"),("四","啟請＋寶誥","4"),("五","開經偈","1"),
             ("六","誦正文｜一遍不趕","10"),("七","北斗呪｜七遍","3"),
             ("八","稱尊號｜文曲紐星君廿一遍","2"),("九","懺悔發願","2"),
             ("十","迴向","1"),("十一","三禮","1"),("十二","收壇｜水倒·布疊·杯扣","1")]
    rows = "".join(f"<tr><td class='no'>{a}</td><td>{b}</td><td class='tm'>{c}′</td></tr>"
                   for a,b,c in steps)
    backs = [("淨口神呪",JINGKOU),("淨身神呪",JINGSHEN),("淨心神呪",JINGXIN),
             ("開經偈",KAIJING_JIE),("啟請",QI_QING),("迴向",HUIXIANG),("尊號",ZUNHAO)]
    bs = "".join(f"<div class='s'>{conv.tr(k)}</div><div class='b'>{conv.tr(v)}</div>" for k,v in backs)
    return f"""<html><head>{HEAD}<style>
@page{{size:105mm 148mm;margin:0}}
.page{{width:105mm;height:148mm;padding:8mm 8mm 7mm;}}
.tt{{font-size:13.5pt;letter-spacing:1.2pt;color:{RED};font-weight:600}}
.st{{font-family:{SANS};font-size:6.6pt;color:#8a7c60;letter-spacing:1px;margin-top:1mm}}
.tb{{width:100%;table-layout:fixed;border-collapse:collapse;margin-top:3mm;font-family:{SANS}}}
td{{font-size:7.3pt;padding:2.05mm 0.8mm;border-bottom:0.12mm dotted #ddd4c0;line-height:1.35}}
td.no{{width:7mm;color:{RED};font-family:{SERIF};font-size:8pt;white-space:nowrap}}
td.tm{{width:7mm;text-align:right;color:#7a7360;font-size:6.6pt}}
.tip{{margin-top:3.5mm;border:0.2mm solid #b8a98a;padding:2.4mm;font-family:{SANS};
  font-size:6.6pt;line-height:1.6;color:#3a342a}}
.s{{font-size:8pt;letter-spacing:0.9pt;color:{RED};margin-top:3.6mm;font-weight:600}}
.b{{font-size:7.6pt;line-height:1.75;text-align:justify}}
.close{{margin-top:4mm;border-top:0.2mm solid #cdc3ae;padding-top:2mm;font-family:{SANS};font-size:5.8pt;line-height:1.6;color:#6b6150}}
.fd{{position:absolute;bottom:3.5mm;left:0;right:0;text-align:center;font-family:{SANS};
  font-size:5.2pt;color:#9a8f78;letter-spacing:1px}}
</style></head><body>
<div class="page">
  <div class="tt">北斗經 · 晨課十二段</div>
  <div class="st">乙酉年生 · 北斗第四玄冥文曲紐星君 · 本命日農曆四月初七</div>
  <table class="tb">{rows}</table>
  <div class="tip"><b>心壇</b>　一塊素布鋪開即壇，一杯淨水即是供；暫不焚香，以水代香。<b>面北</b>，半聲誦。<br>
  <b>忌</b>　六戊日不焚香誦經；喪穢、酒後、大怒不誦。</div>
  <div class="fd">正面 · 次第</div>
</div>
<div class="page">{bs}
  <div class="close">緊日：北斗呪三遍、尊號七遍，正文一遍不減。<br>
  七元隱諱七字見經本，此卡從略；正文另備 A4 背面或長圖。</div>
  <div class="fd">背面 · 骨架文</div>
</div>
</body></html>"""
