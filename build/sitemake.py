# -*- coding: utf-8 -*-
import os, json
import conv
from content import *

OUTDIR = "/home/user/Doubao/chats/38458350635791106/beidou-jing"

BJ = {
 "子": "北斗第一陽明貪狼太星君", "丑": "北斗第二陰精巨門元星君", "亥": "北斗第二陰精巨門元星君",
 "寅": "北斗第三真人祿存真星君", "戌": "北斗第三真人祿存真星君",
 "卯": "北斗第四玄冥文曲紐星君", "酉": "北斗第四玄冥文曲紐星君",
 "辰": "北斗第五丹元廉貞綱星君", "申": "北斗第五丹元廉貞綱星君",
 "巳": "北斗第六北極武曲紀星君", "未": "北斗第六北極武曲紀星君",
 "午": "北斗第七天關破軍關星君",
}
ZODIAC = [("子","鼠"),("丑","牛"),("寅","虎"),("卯","兔"),("辰","龍"),("巳","蛇"),
          ("午","馬"),("未","羊"),("申","猴"),("酉","雞"),("戌","狗"),("亥","豬")]

CSS = '''*{box-sizing:border-box;margin:0;padding:0}
:root{
  --paper:#fbf7ee; --paper2:#f5efe2; --ink:#1d1b16; --ink2:#4a4437;
  --mut:#7d7461; --line:#ddd2b9; --line2:#c9bda1;
  --red:#8a3427; --red2:#a8452f; --gold:#a8853f;
  --serif:"Noto Serif SC","Source Han Serif SC","Songti SC","Noto Serif CJK SC","STSong",serif;
  --sans:"Noto Sans SC","PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif;
}
html{scroll-behavior:smooth}
body{background:var(--paper);color:var(--ink);font-family:var(--serif);
  font-size:17px;line-height:1.95;-webkit-font-smoothing:antialiased;
  background-image:radial-gradient(circle at 20% 0%,#fffdf6 0%,transparent 55%),
  radial-gradient(circle at 90% 100%,#f6efdf 0%,transparent 45%);}
.wrap{max-width:1000px;margin:0 auto;padding:0 28px}
a{color:var(--red);text-decoration:none}
a:hover{text-decoration:underline;text-underline-offset:4px}

/* nav */
.nav{position:sticky;top:0;z-index:50;background:rgba(251,247,238,.92);
  backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.nav .inner{max-width:1000px;margin:0 auto;padding:12px 28px;display:flex;
  align-items:center;gap:20px;font-family:var(--sans);font-size:13.5px;letter-spacing:.06em}
.brand{font-family:var(--serif);font-size:15px;letter-spacing:.3em;color:var(--red);white-space:nowrap}
.navlinks{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;flex:1}
.navlinks::-webkit-scrollbar{display:none}
.navlinks a{color:var(--ink2);padding:6px 10px;border-radius:3px;white-space:nowrap}
.navlinks a:hover{background:var(--paper2);text-decoration:none;color:var(--ink)}
.navlinks a.on{color:var(--red);background:var(--paper2)}

/* hero */
.hero{padding:84px 0 60px;border-bottom:1px solid var(--line)}
.kick{font-family:var(--sans);font-size:12px;letter-spacing:.34em;color:var(--gold);margin-bottom:26px}
h1{font-size:clamp(36px,6.4vw,68px);line-height:1.28;letter-spacing:.02em;font-weight:600}
h1 em{font-style:normal;color:var(--red)}
.lead{max-width:640px;margin-top:28px;font-size:17px;color:var(--ink2)}
.lead b{color:var(--ink)}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:34px;font-family:var(--sans);font-size:12.5px;color:var(--mut)}
.chips span{border:1px solid var(--line2);padding:5px 12px;border-radius:2px;letter-spacing:.05em}

/* section chrome */
section{padding:76px 0;border-bottom:1px solid var(--line)}
.sechead{display:flex;align-items:baseline;gap:18px;margin-bottom:14px}
.num{font-family:var(--sans);font-size:12px;letter-spacing:.3em;color:var(--red);border-bottom:1px solid var(--red);padding-bottom:2px}
h2{font-size:clamp(26px,3.6vw,34px);line-height:1.4;font-weight:600;letter-spacing:.01em}
.dek{max-width:680px;color:var(--ink2);font-size:16px;margin-bottom:40px}
.dek b{color:var(--ink)}

/* 本命 */
.zod{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin:8px 0 30px}
.zod button{font-family:var(--serif);font-size:16px;padding:14px 0 12px;background:transparent;
  border:1px solid var(--line2);color:var(--ink2);cursor:pointer;border-radius:2px;transition:.15s}
.zod button span{display:block;font-family:var(--sans);font-size:11px;color:var(--mut);margin-top:3px;letter-spacing:.15em}
.zod button:hover{border-color:var(--ink2);color:var(--ink)}
.zod button.sel{background:#fff;border-color:var(--red);color:var(--red);box-shadow:inset 0 -2px 0 var(--red)}
.result{border:1px solid var(--line);background:#fffdf6;padding:30px 32px;min-height:120px}
.result .lab{font-family:var(--sans);font-size:11.5px;letter-spacing:.28em;color:var(--mut)}
.result .star{font-size:clamp(22px,3.2vw,30px);color:var(--red);margin:12px 0 6px;letter-spacing:.04em}
.result p{font-size:15.5px;color:var(--ink2)}
.result .hint{margin-top:14px;font-family:var(--sans);font-size:12.5px;color:var(--mut);border-top:1px dotted var(--line2);padding-top:12px}
.result .hint b{color:var(--red);font-family:var(--serif);font-size:15px}

/* 读经 */
.readerbar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-bottom:26px;font-family:var(--sans);font-size:12.5px}
.seg{display:flex;border:1px solid var(--line2);border-radius:2px;overflow:hidden}
.seg button{background:transparent;border:0;padding:7px 14px;font-family:var(--sans);font-size:12.5px;color:var(--ink2);cursor:pointer}
.seg button.on{background:var(--ink);color:var(--paper)}
.readerbar .grow{flex:1}
.modebox{display:flex;align-items:center;gap:6px}
.seglab{font-size:11px;color:var(--mut);white-space:nowrap}
.fs{display:flex;border:1px solid var(--line2);border-radius:2px}
.fs button{background:transparent;border:0;padding:6px 12px;font-family:var(--sans);cursor:pointer;color:var(--ink2)}
.sutra{background:#fffdf7;border:1px solid var(--line);padding:52px 56px;box-shadow:0 1px 0 #fff inset}
.sutra .stitle{text-align:center;font-size:26px;letter-spacing:.16em;color:var(--red);margin-bottom:8px}
.sutra .snote{text-align:center;font-family:var(--sans);font-size:11.5px;color:var(--mut);letter-spacing:.12em;margin-bottom:40px}
.shead{margin:38px 0 12px;color:var(--red);font-size:19px;letter-spacing:.08em;border-left:3px solid var(--red);padding-left:12px}
.shead i{font-family:var(--sans);font-style:normal;font-size:11px;color:var(--mut);letter-spacing:.14em;margin-left:10px}
.para{text-indent:2em;margin-bottom:14px;font-size:calc(18px * var(--fz,1));line-height:2.15;text-align:justify}
.para b{text-indent:0}
.hui{color:var(--red);font-family:var(--sans);font-size:.78em;letter-spacing:.04em}
.hidden{display:none}
body[data-mode="s"] .t{display:none}
body:not([data-mode="s"]) .s{display:none}
.readfoot{margin-top:34px;border-top:1px dotted var(--line2);padding-top:16px;font-family:var(--sans);font-size:12px;color:var(--mut);line-height:1.8}
details.xj{margin-top:10px}
details.xj summary{cursor:pointer;font-family:var(--sans);font-size:13px;color:var(--red)}
details.xj ol{margin:12px 0 0 20px;font-family:var(--sans);font-size:13px;line-height:1.9;color:var(--ink2)}

/* 实操 */
.six{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);border:1px solid var(--line)}
.six div{background:#fffdf7;padding:26px 24px}
.six dt{font-size:26px;color:var(--red);margin-bottom:8px}
.six dd{font-size:14px;color:var(--ink2);line-height:1.85}
.steps{margin-top:52px;border-top:1px solid var(--line)}
.step{border-bottom:1px solid var(--line)}
.step>button{width:100%;background:transparent;border:0;cursor:pointer;display:flex;gap:20px;
  align-items:baseline;padding:20px 4px;text-align:left;font-family:var(--serif);color:var(--ink)}
.step>button:hover{background:var(--paper2)}
.step .sn{font-family:var(--sans);font-size:12px;color:var(--red);letter-spacing:.2em;width:34px;flex:none}
.step .st{font-size:19px;flex:none;width:120px}
.step .sd{font-size:14px;color:var(--mut);flex:1;font-family:var(--sans);line-height:1.6}
.step .sr{font-family:var(--sans);font-size:12px;color:var(--mut)}
.stepbody{padding:0 4px 26px 58px;display:none}
.step.open .stepbody{display:block}
.sayhint{margin:-6px 0 16px;padding:12px 14px;border-left:2px solid var(--gold2);background:rgba(255,255,255,.03);font-size:12.5px;line-height:1.9;color:var(--mut)}
.say{background:var(--paper2);border-left:3px solid var(--gold);padding:18px 22px;margin:14px 0;
  font-size:17px;line-height:2.1;color:var(--ink)}
.say .wm{font-family:var(--sans);font-size:11px;color:var(--mut);letter-spacing:.16em;display:block;margin-bottom:6px}
.right,.wrong{margin-top:12px;font-size:14.5px;line-height:1.9;color:var(--ink2)}
.right b,.wrong b{font-family:var(--sans);font-size:11.5px;letter-spacing:.2em;margin-right:8px}
.right b{color:#3f6b4a}.wrong b{color:var(--red)}
.src{font-family:var(--sans);font-size:12px;color:var(--mut);margin-top:12px}

/* 日课 */
.clock{display:grid;grid-template-columns:1fr 320px;gap:36px;align-items:start}
.timer{border:1px solid var(--line);background:#fffdf7;padding:32px}
.tbig{font-family:var(--sans);font-variant-numeric:tabular-nums;font-size:56px;letter-spacing:.06em;color:var(--ink);line-height:1.2}
.cur{font-size:15px;color:var(--red);margin-top:6px;min-height:26px}
.durs{display:flex;gap:8px;margin:20px 0 8px;flex-wrap:wrap}
.durs button{border:1px solid var(--line2);background:transparent;padding:7px 13px;cursor:pointer;
  font-family:var(--sans);font-size:12.5px;color:var(--ink2)}
.durs button.sel{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.tbtn{display:flex;gap:10px;margin-top:18px}
.tbtn button{flex:1;padding:13px 0;border:1px solid var(--ink);background:var(--ink);color:var(--paper);
  cursor:pointer;font-family:var(--sans);font-size:13.5px;letter-spacing:.1em;border-radius:2px}
.tbtn button.ghost{background:transparent;color:var(--ink2);border-color:var(--line2)}
.tbtn button:disabled{opacity:.4;cursor:not-allowed}
.plist{border-top:1px solid var(--line)}
.pr{display:flex;align-items:center;gap:12px;padding:11px 2px;border-bottom:1px dotted var(--line2);
  font-family:var(--sans);font-size:13px;color:var(--ink2);cursor:pointer}
.pr:hover{background:var(--paper2)}
.pr .box{width:15px;height:15px;border:1px solid var(--line2);flex:none;display:grid;place-items:center;
  font-size:11px;color:var(--red)}
.pr.done .box{border-color:var(--green,#3f6b4a);background:#eef4ee;color:#3f6b4a}
.pr.done{color:var(--mut)}
.pr .pmin{margin-left:auto;font-variant-numeric:tabular-nums;font-size:11.5px;color:var(--mut)}
.pr.now{color:var(--red);font-weight:500}
.pr.now .box{border-color:var(--red)}
.hd2{font-family:var(--sans);font-size:11.5px;letter-spacing:.26em;color:var(--red);margin-bottom:14px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border:1px solid var(--line);margin-top:34px}
.stats div{background:#fffdf7;padding:20px 18px}
.stats .v{font-family:var(--sans);font-size:30px;color:var(--red);font-variant-numeric:tabular-nums;line-height:1.2}
.stats .k{font-family:var(--sans);font-size:11.5px;color:var(--mut);letter-spacing:.16em;margin-top:4px}
.grid49{display:grid;grid-template-columns:repeat(10,1fr);gap:6px;margin-top:26px}
.c49{aspect-ratio:1;border:1px solid var(--line2);display:grid;place-items:center;
  font-family:var(--sans);font-size:10.5px;color:#b7ac93}
.c49.f{border-color:var(--red);background:var(--red);color:#fff}
.c49.today{outline:2px solid var(--gold);outline-offset:2px}
.acts{display:flex;gap:14px;margin-top:22px;font-family:var(--sans);font-size:12.5px}
.acts button{background:transparent;border:1px solid var(--line2);padding:7px 13px;cursor:pointer;color:var(--ink2)}
.acts button:hover{border-color:var(--ink2)}
.note{margin-top:18px;font-family:var(--sans);font-size:12px;color:var(--mut);line-height:1.8}

/* 术语 */
table.t{border-collapse:collapse;width:100%}
table.t th{font-family:var(--sans);font-size:11.5px;letter-spacing:.2em;color:var(--mut);
  text-align:left;padding:10px 12px;border-bottom:1px solid var(--ink2)}
table.t td{padding:13px 12px;border-bottom:1px dotted var(--line2);font-size:14.5px;line-height:1.85;vertical-align:top}
table.t td.w{font-size:17px;color:var(--red);white-space:nowrap}
table.t td.s{font-family:var(--sans);font-size:11.5px;color:var(--mut);white-space:nowrap}

/* 疑难 */
details.faq{border-top:1px solid var(--line)}
details.faq summary{cursor:pointer;padding:22px 4px;font-size:17px;display:flex;gap:16px;align-items:baseline;
  border-bottom:1px solid var(--line);list-style:none}
details.faq summary::-webkit-details-marker{display:none}
details.faq summary:before{content:"＋";font-family:var(--sans);font-size:14px;color:var(--red);flex:none}
details.faq[open] summary:before{content:"－"}
details.faq .a{padding:20px 4px 24px 34px;color:var(--ink2);font-size:15.5px;border-bottom:1px solid var(--line)}
details.faq .a p+p{margin-top:12px}

/* 底本 */
.cols{display:grid;grid-template-columns:1fr 1fr;gap:52px}
.cols h3{font-size:17px;margin-bottom:10px;color:var(--red)}
.cols p,.cols li{font-size:14.5px;color:var(--ink2);line-height:1.9}
.cols ul{margin-left:18px}
.tail{padding:56px 0 96px;font-family:var(--sans);font-size:12.5px;color:var(--mut);line-height:1.9}
.tail b{color:var(--ink2)}

@media(max-width:880px){
  .wrap{padding:0 20px}
  .six{grid-template-columns:1fr 1fr}
  .clock{grid-template-columns:1fr}
  .cols{grid-template-columns:1fr;gap:32px}
  .zod{grid-template-columns:repeat(4,1fr)}
  .sutra{padding:32px 22px}
  .para{font-size:calc(16.5px * var(--fz,1));line-height:2.05}
  .grid49{grid-template-columns:repeat(7,1fr)}
  .nav .inner{padding:10px 16px;gap:10px}
  .navlinks{overflow-x:auto;scrollbar-width:none}
  .navlinks::-webkit-scrollbar{display:none}
  .fs{display:none}
  .step .st{width:auto}
  .step .sd{display:none}
  section{padding:56px 0}
  .stats{grid-template-columns:repeat(2,1fr)}
}
'''

import html as _h
from opencc import OpenCC
T2S = OpenCC('t2s')

E24_S = "；".join(f"大圣北斗七元君，能解{k}厄" for k in E24) + "。"
E24_T = conv.tr(E24_S)
STARS_T = "；".join(f"{n}（{a}生人屬之）" for n,a in STARS) + "；" + "；".join(n for n,a in TAIS) + "。"

def esc(s): return _h.escape(s, quote=False)
def Z(x): return T2S.convert(x).replace("呪","咒")
def S(x): return esc(T2S.convert(x).replace("呪","咒"))   # 繁体→简体

STARS_S = "；".join(f"{S(n)}（{a}生人属之）" for n,a in STARS) + "；" + "；".join(S(n) for n,a in TAIS) + "。"

def fillt(s, v=None):
    v = v or {"名":"","名2":"自身","星":"本命星君","簡":"","日":"農曆生辰"}
    for k,val in v.items(): s = s.replace("{"+k+"}", val)
    return s

def HUI(x): return x.replace('〔諱〕','<span class="hui">〔諱〕</span>')
def _qi(s):
    for a,b in (("正氣","正炁"),("正气","正炁"),("真氣","真炁"),("真气","真炁"),
                ("道氣","道炁"),("道气","道炁"),("氣神","炁神"),("气神","炁神")):
        s = s.replace(a,b)
    return s

def para_pair(t_text, s_text):
    return (f"<p class='para t'>{HUI(t_text)}</p>\n"
            f"<p class='para s'>{HUI(_qi(s_text))}</p>")

def sutra_block():
    secs = [
      ("淨口神呪","科儀通行",[(JINGKOU,)],),
      ("淨身神呪","",[(JINGSHEN,)]) ,
      ("淨心神呪","",[(JINGXIN,)]) ,
      ("開經讚","",[(KAIJING_ZAN,)]) ,
      ("啟　請","簡啟請 · 自撰",[(QI_QING,)]) ,
      ("北斗延生寶誥","",[(BAOGAO,)]) ,
      ("開經偈","",[(KAIJING_JIE,)]) ,
      ("太上玄靈北斗本命延生真經","經本正文",
        [(p,) for p in FULL_PARAS] + [(E24_S,)] + [(p,) for p in FULL_PARAS2] + [("STARS",)]
        + [(p,) for p in FULL_PARAS3] + [("".join(ZAN_JIA),)] + [(FULL_END,)]) ,
    ]
    out=[]
    for title, mark, ps in secs:
        m = f"<i>{mark}</i>" if mark else ""
        out.append(f"<div class='shead t'>{conv.tr(title)}{m}</div><div class='shead s'>{T2S.convert(title)}{m}</div>")
        for (p,) in ps:
            if p == "STARS":
                out.append("<div id='stars' class='cut'>")
                out.append(para_pair(STARS_T, STARS_S))
                out.append("</div>")
            elif p == E24_S:
                out.append("<div id='e24' class='cut'>")
                out.append(para_pair(E24_T, E24_S))
                out.append("</div>")
            else:
                out.append(para_pair(conv.tr(p), p))
    return "\n".join(out)

ZOD_HTML = "".join(
  f"<button data-z='{z}'><em>{z}</em><span>{Z(a)}</span></button>" for z,a in ZODIAC)

TERMS = [
 ("本命星君","北斗七元中，按生年地支所配的那一位。一生不变，不按八字喜忌、不按名字笔画、不分男女。","經本 · 名號段"),
 ("本命日","一年一次的那天，多为农历生辰；另一口径是与生年干支相同之日，六十日一遇。日课以生辰为主。","經本 · 本命之日"),
 ("北斗下日","北斗真官下降之日。经中未列具体，通行历表以每月初三、廿七为准，各家历表有异。","經本 · 北斗下日"),
 ("七元","北斗七星各有一位星君：貪狼、巨門、祿存、文曲、廉貞、武曲、破軍。另有第八洞明外輔、第九隱光內弼，合称九皇。","經本 · 名號段"),
 ("三台","上台虛精開德、中台六淳司空、下台曲生司祿。主命籍，不配生肖，通礼即可。","經本 · 名號段"),
 ("斗姥 · 紫光金后","北斗七元之母，全称紫光金尊圣德天后。启请时先请斗父斗母，再请七元。","科儀通行"),
 ("炁","先天之炁，与后天呼吸之「氣」分判。经中「元皇正炁，來合我身」，不可写作「气」。","經本 · 北斗呪"),
 ("諱字","隐秘不传之字，此处指咒末七元隐讳。只可照本描诵，不可改字、拆解、简化。","經本 · 北斗呪"),
 ("齋醮","斋是净身洁食，醮是设坛祭神。经许「修齋設醮」，也许「酌水獻花」，随力而定。","經本 · 修齋設醮"),
 ("章醮","上章设醮，须表文、执事，属「行法事」。家诵不称建醮，只称持经。","經本 · 隨力章醮"),
 ("奪祿減筭","本命限期将至而不修斋者，天司夺其禄、减其寿算。筭即算，寿数。","經本 · 天司奪祿"),
 ("三途 · 諸趣","三途即三恶道；诸趣即六道。经言毁谤真文者「淪沒三途，漂沉諸趣」。","經本"),
 ("迍邅","zhūn zhān，困顿难行。经言「連年困篤，累歲迍邅」。","經本 · 北辰段"),
 ("塚訟徵呼","冢讼，指亡故亲眷在阴司牵讼相呼。与「先亡復連」同属一类厄。","經本 · 北辰段"),
 ("復連","先亡牵连现世之厄。一本作「伏連」，义同。","經本 · 解厄段"),
 ("三災九厄","三灾即三灾厄，九厄泛指诸厄。经列二十四厄，自三灾至水火。","經本 · 解厄段"),
 ("南陵使者三千人","本命真官降驾时的护从。与「北斗真君七千神將」并举。","經本"),
 ("十戒仙官","受持读诵者，天师誓与十戒仙官所在拥护。十戒即道门十戒。","經本 · 末段"),
 ("隨力建功","随自己的能力建坛行事。这是经里给无坛、无财者留的门。","經本 · 修齋段"),
 ("酌水獻花","以一杯水、一枝花为供。经许贫穷无力者以此行持，亦不虚过本命限期。","經本 · 本命段"),
 ("非人勿示","经末自戒：此经不轻示非人。属传经规矩，非指某类人。","經本 · 末段"),
 ("心壇","本站所立之名：一块素布、一杯净水、面北而立。无坛场、无法器，随设随收。","今人方便說"),
 ("六戊日","戊子、戊寅、戊辰、戊午、戊申、戊戌六日。道门通例不朝真、不焚香诵经。","道門通例"),
 ("三元八節","三元：正月十五、七月十五、十月十五；八节：二分二至四立。经列为转经之日。","經本"),
 ("本命限期","本命真官下降之日，亦即本命日。经言此日不修，则为「輕生迷本」。","經本"),
 ("奪筭","见「奪祿減筭」。","經本"),
]

STEPS = [
 dict(n="一", t="淨手立壇", d="铺布、取水、面北三揖", m=3,
   say=None,
   do="铺坛布，摆一只空杯，接一杯自来水，放到布的北端。站定，面北，三揖。揖时不必念词，心里一句「志心皈命禮」即可。",
   right="布一铺开，这块地方就算坛；动作慢一点，让身体知道「要开始了」。",
   wrong="边铺边刷手机；把坛布当桌布顺手堆东西；水杯用自己平时喝水的杯子。",
   src="經：或於觀宇，或在家庭，隨力建功。／窮者能酌水獻花，冥心望北極。"),
 dict(n="二", t="三淨呪", d="净口、净身、净心，各三遍", m=2,
   say=("淨口神呪","丹朱口神，吐穢除氛。舌神正倫，通命養神。羅千齒神，卻邪衛真。喉神虎賁，炁神引津。心神丹元，令我通真。思神煉液，道炁長存。急急如律令。"),
   do="三咒连着念，各三遍。先口、再身、再心，顺序不能倒——口不净则声不清，身不净则气不宁，心不净则念不专。",
   right="低声、连读、一口气一串；念到「急急如律令」稍顿，再起下一咒。",
   wrong="只念净口咒就进正文；三咒混成一段念；越念越快像赶场。",
   src="科儀通行文，非經本原文。"),
 dict(n="三", t="開經讚", d="一遍", m=1,
   say=("開經讚","寂寂至無宗，虛峙劫仞阿。豁落洞玄文，誰測此幽遐。一入大乘路，孰計年劫多。不生亦不滅，欲生因蓮花。超凌三界途，慈心解世羅。真人無上德，世世為仙家。"),
   do="一遍，慢。这是给整部经定调的一段，不是开场白。",
   right="按句读断，四句一顿；念完停半口气再启请。",
   wrong="当口号一口气冲完；或者干脆跳过。",
   src="科儀通行，諸本文字小異。"),
 dict(n="四", t="啟請", d="简启请一遍，北斗延生宝诰一遍", m=4,
   say=("簡啟請 · 自撰","志心皈命禮。奉請三清三境三寶天尊、斗父斗母、北斗九皇七元星君、本命{簡}星君、南陵使者三千人、北斗七千神將，降臨壇所，納此誦持。"),
   do="先念简启请，报自己名字（「弟子某某」），点明本命星君；再念宝诰一遍。两段之间停一停，让「已告」这件事成立。",
   right="启请时报名字、报本命星君；宝诰念到「延生保命天尊」收住。",
   wrong="只念宝诰不启请——未告而诵，是这一套里最容易犯的错。",
   src="啟請為今人自撰；寶誥為科儀通行文。"),
 dict(n="五", t="開經偈", d="一遍", m=1,
   say=("開經偈","仰啟中天聖，尊居北斗垣。宣威司造化，垂象制乾坤。廣設皈依路，大開解謝門。延齡與度厄，持誦各霑恩。"),
   do="一遍。念完这一句，才算翻到正文。",
   right="慢念，尤其「延齡與度厄，持誦各霑恩」两句，是这部经的许愿。",
   wrong="和正文第一句连成一串。",
   src="科儀通行。"),
 dict(n="六", t="誦正文", d="「爾時」至「信受奉行」，一遍，不趕", m=10,
   say=None,
   do="从「爾時，太上老君以永壽元年正月七日」起，到「天師稽首禮謝，信受奉行」止。一遍约十到十二分钟。中途断了，从那一段重起，不必整遍重来。",
   right="字字分明，句尾不吞；遇见生僻字（迍邅、塚訟、蠲除）慢下来读准，别含糊过去。",
   wrong="赶速度；跳「解厄」二十四条；一边念一边想待办事项。",
   src="經本正文。一遍為常課，三、七、二十一隨力。"),
 dict(n="七", t="北斗呪", d="七遍（紧日三遍）", m=3,
   say=("北斗呪","北斗九辰，中天大神。上朝金闕，下覆崑崙。調理綱紀，統制乾坤。大魁貪狼，巨門祿存。文曲廉貞，武曲破軍。高上玉皇，紫微帝君。大周天界，細入微塵。何災不滅，何福不臻。元皇正炁，來合我身。天罡所指，晝夜常輪。俗居小人，好道求靈。願見尊儀，永保長生。三台虛精，六淳曲生。生我養我，護我身形。魁〔諱〕〔諱〕䰢魓〔諱〕魒，尊帝急急如律令！"),
   do="七遍，一遍约二十五秒。咒末七字隐讳，照经本描过；电子本此处以〔諱〕代位，不可自己编字形。",
   right="咒是整段连诵，不拆句；七遍用念珠或心里数，别数出声。",
   wrong="把「元皇正炁」念成「正气」；跳过七讳；遍数随口报。",
   src="經本 · 即說北斗呪曰。"),
 dict(n="八", t="稱尊號", d="所配星君全名，二十一遍（紧日七遍）", m=2,
   say=("尊號","至心朝禮，{星}。"),
   hint="通用版此句为占位符，不是要念「本命星君」四字：真念时换成你自己那一位的全名，如「北斗第四玄冥文曲纽星君」。上方「认星」选定生肖、或填入生辰后点「生成实操方案」，此处会自动替换。",
   do="只称自己那一位，二十一遍。一称一揖太累，可一称一合掌、或一称拨一颗珠。",
   right="慢，让名号在口里成形；最后三遍收声，只动唇。",
   wrong="七位一起称（除非你行通礼）；越念越快；数到二十就松劲。",
   src="經本 · 常持誦七元真君所屬尊號。"),
 dict(n="九", t="懺悔發願", d="至心忏悔，禀明所求，不求非分", m=2,
   say=("懺悔 · 自撰","弟子{名}自無始以來，罪業牽纏。今對北斗七元真君前，至心懺悔，願罪業消除，災衰洗蕩。"),
   do="先忏（认自己哪件事做错了，说具体的），再愿（求什么，说到能做到的地步）。",
   right="说具体的一件事；求平安、求病愈、求眷属安宁，都合经意。",
   wrong="笼统背词；求损人、求暴富、求不该得的；许下做不到的愿。",
   src="經：隨心禱祝，善無不應。"),
 dict(n="十", t="迴向", d="一遍", m=1,
   say=("迴向 · 自撰","誦經功德，迴向{名2}、現世眷屬、累劫冤親：災厄蠲除，福壽資命，道心不退，永離輪迴。"),
   do="点名回向：先冤亲，再眷属，最后自己。不回向，这一遍就散在空气里。",
   right="念到名字时停一拍，心里过一遍那个人的脸。",
   wrong="不回向；混入佛门回向文或佛号——两套不相杂。",
   src="經：功沾水陸，善及存亡。"),
 dict(n="十一", t="三禮", d="三揖", m=1,
   say=None,
   do="起身，三揖。第一揖谢经，第二揖谢己，第三揖谢今日还能念。",
   right="慢，三次之间呼吸一次。",
   wrong="边揖边看表，或者干脆省掉。",
   src="科儀通例。"),
 dict(n="十二", t="收壇", d="水倒净处，布叠起，杯扣放", m=1,
   say=None,
   do="水倒进花盆或下水，杯口朝下扣在布上，布叠起收进固定角落。",
   right="动作完整，等于送神归位；收完再说话、再看手机。",
   wrong="诵完就走，水留到晚上；布摊着不收。",
   src="今人方便法。"),
]

FAQ = [
 ("經前的三淨咒、開經讚、寶誥、開經偈，是經文嗎？能省嗎？",
  ["不是经文，是科仪层。道藏本《北斗经》开篇即「尔时，太上老君以永寿元年正月七日……」；通行单行本才在经前加这三咒、一赞、一诰、一偈。本站照录照用，只标来源层级——标注说明「这句是谁的」，不是判它不能念。",
   "它们出自道门通行诵经仪范，净口身意、报名字、赞德、入经，念之无过。设心坛无香无像时，三净咒尤其值得留：它补的正是洒净焚香本该带来的那道「开始了」的界。",
   "取舍：常课全上，约二十五分钟；紧日三咒各一遍，省开经赞与开经偈，宝诰可留；最简三咒各一遍加启请。唯启请不可省——未告而诵，是这套里最容易犯的错。"]),
 ("沒有壇、沒有香，只有一個陽台，能念嗎？",
  ["能。这不是将就，是经里明许的路：「或於觀宇，或在家庭，隨力建功」；连最穷的人，「能酌水獻花，冥心望北極，稽首禮拜，念本命真君名號者，亦不虛過本命限期」。",
   "一块素布、一只杯、一杯自来水，就是坛。香可以暂缺，以水代香；但不要用电子香、香薰、假花——有形无实，不如没有。"]),
 ("我只认简体，念简体本算不算数？",
  ["算。功德不在字形，在字字分明、心不散乱、依仪而行。大陆宫观也有简体横排的流通本。",
   "但简化有三处实质损失，得知道：一是「炁」与「氣」，先天后天之别没了；二是「呪」与「咒」、异体字所带的版本痕迹被抹平；三是咒末七元隐讳本无简体。所以本站正文用繁体、注解用简体，是为「保真」，不是为「取效」。"]),
 ("家里人不信、甚至反对，怎么办？",
  ["心坛的好处就在小：一块布、一杯水，五分钟铺开、一分钟收起，不占地方、不摆神像、不烧香。",
   "低调、按时、不劝人。别人问起，就说「念会儿书」。真要遇上强硬反对，先停形式、只持尊号——行住坐卧都能念，不必非在阳台。"]),
 ("女的能不能誦？月事期間能不能進壇？",
  ["经里没有任何一句限制女性诵持，反而明说「凡有男女」。所以「能不能」的答案是能。",
   "至于月事「不入坛」是旧时习俗，不是经戒。你要遵，可以只默持尊号、不启请、不动供水；不遵，也无碍。这条各人自择，不必互相指责。"]),
 ("六戊日到底禁什麼？撞上了怎麼辦？",
  ["六戊即戊子、戊寅、戊辰、戊午、戊申、戊戌六日，道门通例不动土、不朝真、不焚香诵经。",
   "撞上就顺延一日，或当天只持尊号、不做启请与回向。不必因为断一天就自认前功尽弃。"]),
 ("要不要師父？要不要受籙？",
  ["诵经不必。经里给普通人留的就是「随力」二字，你照本念，本身就是持经之人。",
   "需要师承的是书符、上表、行法事、建醮这些——那些不是「念经」，是「做法事」，别自己在家办。"]),
 ("念錯字、念漏一段，怎麼辦？",
  ["停下来，改正，从那句起重念。漏了一整段，从该段开头重起，不必整遍推倒。",
   "最忌的是明知念错还一路含糊往下赶——那不是「不打紧」，那是把「字字分明」这一条废了。"]),
 ("能不能求財、求考試、求姻緣？",
  ["经说「隨心禱祝，善無不應」，边界也在同一段：善。求衣食无乏、求考试顺利、求眷属和顺，都合。",
   "求暴富、求损人、求本不该得的，不必开口——不是不灵，是不合。"]),
 ("能不能給亡人念？",
  ["可以。经说「功沾水陸，善及存亡」，回向里加上先亡的名字即可。",
   "但别把这部经当成丧仪专用；它是本命经，先为自己念，回向时带上亡人。"]),
 ("一天幾遍？多久見效？",
  ["一遍是常课，紧日也不减正文。有人加至三遍、七遍，随力。",
   "见效不在遍数，在「不断」。经自己说「本命限期」一年一度，你把这一年守住了，才算走完一轮。别拿感应当成绩单。"]),
 ("咒末那幾個字為什麼是〔諱〕？",
  ["那七个字是七元隐讳，属「字」不属「词」，本无简体，也不该由人代造。",
   "电子字库缺其中三个字形（CJK 扩展 B 区），所以以〔諱〕代位，并在校记里写明「誊正时照经本描录」。这是留白，不是错字。"]),
 ("用手機念、看電子經本，行不行？",
  ["行。三件事守住：不置秽处（别放卫生间、别压枕下）、不卧床翻看、不边念边刷别的。",
   "纸质本的好处是「收起来」这个动作明确；电子本靠自律。"]),
 ("能不能同時修別的門路？",
  ["可以，但一次只专一法。别把两套仪轨缝在一起——启请混佛号、回向混密咒，最忌这种「不伦」。",
   "要换，就把这一门告一段落再换，别今天北斗、明天准提地换着念。"]),
 ("念的時候走神、犯困，怎麼辦？",
  ["走神：不必从头，从当前那一段的第一句找回，接着念。",
   "犯困：起身、开窗、喝口水，回来从那一段接着念。经里没让你硬撑，硬撑出来的只是瞌睡。"]),
]

EX_CSS = """
nav{position:sticky;top:0;z-index:9;background:rgba(15,14,12,.94);border-bottom:1px solid var(--line);backdrop-filter:blur(6px)}
nav .in{max-width:1080px;margin:0 auto;display:flex;gap:18px;align-items:center;padding:10px 20px;overflow-x:auto;white-space:nowrap}
nav b{font-family:var(--kai);font-size:15px;color:var(--gold);letter-spacing:.08em}
nav a{font-size:12.5px;color:var(--ink2);text-decoration:none;letter-spacing:.1em}
nav a:hover{color:var(--gold2)}
.tools{margin-left:auto;display:flex;gap:6px}
.tools button{background:none;border:1px solid var(--line);color:var(--ink2);font-size:12px;padding:4px 9px;border-radius:2px;cursor:pointer;font-family:var(--song)}
.tools button.on{border-color:var(--gold);color:var(--gold)}
.wrap{max-width:1080px;margin:0 auto;padding:0 22px}
.hero{padding:88px 0 54px;border-bottom:1px solid var(--line)}
.hero .k{font-size:12px;letter-spacing:.3em;color:var(--gold);margin-bottom:22px}
.hero h1{font-family:var(--kai);font-size:clamp(34px,6vw,62px);line-height:1.24;margin:0 0 20px;font-weight:400;letter-spacing:.04em}
.hero h1 small{display:block;font-size:16px;letter-spacing:.26em;color:var(--ink2);margin-top:16px;font-family:var(--song)}
.hero p{max-width:640px;color:var(--ink2);font-size:15.5px;line-height:2;margin:0}
.guide{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin:44px 0 0}
.guide div{background:#131210;padding:20px 22px}
.guide em{font-family:var(--kai);font-size:26px;color:var(--gold);font-style:normal;display:block;margin-bottom:10px}
.guide span{font-size:13.5px;color:var(--ink2);line-height:1.8}
.sec{padding:62px 0;border-bottom:1px solid var(--line)}
.sec h2{font-family:var(--kai);font-size:30px;font-weight:400;margin:0 0 6px;letter-spacing:.06em}
.sec h2 span{font-size:12px;letter-spacing:.24em;color:var(--gold);display:block;margin-bottom:12px}
.sec .lead{color:var(--ink2);font-size:14.5px;line-height:2;max-width:760px;margin:0 0 30px}
.zod{display:grid;grid-template-columns:repeat(6,1fr);gap:1px;background:var(--line);border:1px solid var(--line)}
.zod button{background:#131210;border:0;padding:14px 4px;cursor:pointer;color:var(--ink2);transition:.15s}
.zod button:hover{background:#191713}
.zod button.on{background:#1d1a15}
.zod button.on em,.zod button.on span{color:var(--gold)}
.zod em{font-style:normal;font-family:var(--kai);font-size:20px;display:block}
.zod span{font-size:11px;letter-spacing:.1em;opacity:.7}
.res{border:1px solid var(--gold);padding:26px 28px;margin-top:22px;background:linear-gradient(180deg,#191612,#131210)}
.res .t1{font-size:12px;letter-spacing:.26em;color:var(--gold);margin-bottom:12px}
.res .t2{font-family:var(--kai);font-size:26px;margin:0 0 10px}
.res .t3{font-size:14px;color:var(--ink2);line-height:1.9}
.tb2{width:100%;border-collapse:collapse;margin-top:26px;font-size:13.5px}
.tb2 th,.tb2 td{border:1px solid var(--line);padding:9px 12px;text-align:left}
.tb2 th{background:#191713;color:var(--gold2);font-weight:400;letter-spacing:.1em}
.tb2 td.on{color:var(--gold)}
.six{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1px;background:var(--line);border:1px solid var(--line)}
.six div{background:#131210;padding:18px 20px}
.six b{font-family:var(--kai);font-size:17px;color:var(--gold2);font-weight:400;display:block;margin-bottom:8px}
.six span{font-size:13px;color:var(--ink2);line-height:1.8}
.warn{border-left:2px solid var(--red);background:#17120f;padding:16px 20px;margin-top:22px;font-size:13.5px;color:var(--ink2);line-height:1.95}
.warn b{color:var(--red);font-weight:400;letter-spacing:.1em}
.step{border:1px solid var(--line);margin-bottom:1px;background:#131210}
.step summary{list-style:none;cursor:pointer;padding:16px 20px;display:flex;gap:16px;align-items:baseline}
.step summary::-webkit-details-marker{display:none}
.step summary em{font-family:var(--kai);font-style:normal;font-size:15px;color:var(--gold);min-width:2em}
.step summary b{font-family:var(--kai);font-weight:400;font-size:19px;letter-spacing:.04em}
.step summary small{color:var(--ink3);font-size:12.5px;margin-left:auto;white-space:nowrap;letter-spacing:.06em}
.step[open] summary{border-bottom:1px solid var(--line);background:#191713}
.step .bd{padding:20px 22px 24px}
.step .bd p{font-size:14px;line-height:2;color:var(--ink2);margin:0 0 14px}
.step .bd .say{border-left:2px solid var(--gold);background:#0f0e0c;padding:14px 18px;margin:0 0 16px;font-family:var(--kai);font-size:15px;line-height:2.1;color:var(--ink)}
.step .bd .say i{display:block;font-family:var(--song);font-style:normal;font-size:11px;letter-spacing:.2em;color:var(--gold);margin-bottom:8px}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--line);border:1px solid var(--line);margin:0 0 14px}
.duo div{background:#131210;padding:14px 16px;font-size:13px;line-height:1.85;color:var(--ink2)}
.duo div b{display:block;font-size:11px;letter-spacing:.2em;margin-bottom:7px;font-weight:400}
.duo .ok b{color:#7d8f6a}
.duo .no b{color:var(--red)}
.step .bd .src{font-size:11.5px;color:var(--ink3);letter-spacing:.06em;margin:0}
.timer{border:1px solid var(--line);background:#131210;padding:22px}
.timer .clk{font-family:var(--kai);font-size:52px;letter-spacing:.06em;color:var(--gold)}
.timer .st{font-size:12.5px;color:var(--ink3);letter-spacing:.1em;margin:6px 0 18px}
.timer .btns{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:18px}
.timer button{background:#191713;border:1px solid var(--line);color:var(--ink2);padding:9px 18px;font-family:var(--song);font-size:13px;cursor:pointer;letter-spacing:.1em}
.timer button:hover{border-color:var(--gold);color:var(--gold)}
.tlist{display:grid;gap:1px;background:var(--line)}
.tlist div{background:#131210;padding:8px 14px;display:flex;font-size:13px;color:var(--ink3)}
.tlist div.cur{background:#1d1a15;color:var(--gold)}
.tlist div.done{color:#7d8f6a}
.tlist div span:last-child{margin-left:auto;font-variant-numeric:tabular-nums}
.rec{margin-top:26px;border:1px solid var(--line);background:#131210;padding:22px}
.rec h3{font-family:var(--kai);font-size:18px;font-weight:400;margin:0 0 14px;color:var(--gold2)}
.grid49{display:grid;grid-template-columns:repeat(7,1fr);gap:5px;margin-bottom:18px}
.grid49 i{aspect-ratio:1;border:1px solid var(--line);display:block}
.grid49 i.f{background:#3b3323;border-color:#5a4c33}
.bars{display:flex;align-items:flex-end;gap:4px;height:64px;margin-bottom:8px}
.bars i{flex:1;background:#3b3323;min-height:2px;display:block}
.stat{font-size:13px;color:var(--ink2);letter-spacing:.06em}
.stat b{color:var(--gold);font-family:var(--kai);font-size:20px;font-weight:400}
.rec .btns{display:flex;gap:10px;margin-top:16px;flex-wrap:wrap}
.rec button{background:#191713;border:1px solid var(--line);color:var(--ink2);padding:9px 18px;font-family:var(--song);font-size:13px;cursor:pointer}
.rec button:hover{border-color:var(--gold);color:var(--gold)}
.faq details{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;padding:16px 0;font-size:14.5px;color:var(--ink);line-height:1.7}
.faq summary::marker{color:var(--gold)}
.faq details p{color:var(--ink2);font-size:13.5px;line-height:2;margin:0 0 12px;padding-left:3px}
.terms .row{display:grid;grid-template-columns:120px 1fr 130px;gap:16px;padding:14px 0;border-bottom:1px solid var(--line);font-size:13.5px}
.terms .row b{font-family:var(--kai);font-size:16px;color:var(--gold2);font-weight:400}
.terms .row p{margin:0;color:var(--ink2);line-height:1.85}
.terms .row small{color:var(--ink3);font-size:11px;letter-spacing:.05em;line-height:1.7}
.ben p{font-size:13.5px;color:var(--ink2);line-height:2.05;margin:0 0 14px}
.xiao{border:1px solid var(--line);background:#131210;padding:18px 20px;font-size:12.5px;line-height:1.95;color:var(--ink2);margin:18px 0}
.xiao b{color:var(--gold2);font-weight:400;letter-spacing:.14em;display:block;margin-bottom:8px}
footer{padding:46px 0 70px;font-size:12px;color:var(--ink3);letter-spacing:.08em;line-height:2}
body.reader #e24,body.reader #stars{display:none}
"""


ZNAME = dict((b,a) for b,a in ZODIAC)
ORD = dict((i+1,n) for i,n in enumerate("一二三四五六七"))
STAR_ROWS = "".join(
  f"<tr><td class='w'>{Z(ZNAME[a[:1]])}</td><td>{Z(a)}</td><td>{esc(name)}</td><td class='sc'>{esc(Z(ORD[i+1]))}</td></tr>"
  for i,(name,a) in enumerate(STARS))

TERM_HTML = "".join(
  f"<tr><td class='w'>{esc(Z(k))}</td><td>{esc(Z(v))}</td><td class='sc'>{esc(Z(s))}</td></tr>" for k,v,s in TERMS)

def _step(sd):
    say = ""
    if sd["say"]:
        head, body = sd["say"]
        say = (f"<div class='say'><span class='wm'>念 · {esc(head)}</span>"
               f"{HUI(esc(fillt(conv.tr(body))))}</div>") + (
          f"<div class='sayhint'>{esc(Z(sd['hint']))}</div>" if sd.get("hint") else "")
    return (f"<div class='step'><button><span class='sn'>{sd['n']}</span>"
            f"<span class='st'>{esc(Z(sd['t']))}</span><span class='sd'>{esc(Z(sd['d']))}</span>"
            f"<span class='sr'>{sd['m']}分</span></button>"
            f"<div class='stepbody'><p>{esc(Z(sd['do']))}</p>{say}"
            f"<div class='right'><b>做对</b>{esc(Z(sd['right']))}</div>"
            f"<div class='wrong'><b>做错</b>{esc(Z(sd['wrong']))}</div>"
            f"<p class='src'>出处 · {esc(Z(sd['src']))}</p></div></div>")

STEP_HTML = "".join(_step(s) for s in STEPS)

FAQ_HTML = "".join(
  f"<details class='faq'><summary>{esc(Z(q))}</summary><div class='a'>"
  + "".join(f"<p>{esc(Z(a))}</p>" for a in ans) + "</div></details>"
  for q,ans in FAQ)

XIAOJI_HTML = "".join(f"{i+1}. {esc(x)}<br>" for i,x in enumerate(XIAOJI))
SUTRA = sutra_block()


BODY = f"""
<div class="nav"><div class="inner">
  <span class="brand">北斗本命经 · 晨课</span>
  <div class="navlinks">
    <a href="#xing">认星</a><a href="#tan">立坛</a><a href="#ci">次第</a>
    <a href="#ke">日课</a><a href="#jing">经文</a><a href="#shu">名相</a>
    <a href="#wen">疑难</a><a href="#ben">底本</a>
  </div>
  <div class="fs"><button data-f="-1">字−</button><button data-f="1">字＋</button></div>
</div></div>

<div class="wrap">
<div class="hero">
  <div class="kick">太上玄靈北斗本命延生真經</div>
  <h1>一块布，一杯水，<br><em>二十分钟</em>。</h1>
  <p class="lead">不设像 · 不焚香 · 只照本念。这部经是给普通人的：经里自己留了路，{S("或于观宇，或在家庭，随力建功")}——宫观可以，家里也可以；有香可以，{S("酌水献花")}也可以。下面不是讲解，是每天照著走一遍的东西。</p>
  <div class="chips"><span>十二段次第</span><span>心坛六要</span><span>一日一遍 · 约二十五分钟</span><span>免登录 · 记录只存本机</span></div>
</div>
</div>

<section id="xing"><div class="wrap">
  <div class="sechead"><span class="num">00 · 认星</span><h2>你的本命星君是哪一位</h2></div>
  <p class="dek">北斗七元按生年地支配人，一生不变：{S("子属贪狼，丑亥属巨门，寅戌属禄存，卯酉属文曲，辰申属廉贞，巳未属武曲，午属破军")}。<b>不看八字喜忌、不看名字笔画、不分男女。</b>点你的生肖，或点下表任一行。</p>
  <div class="zod">{ZOD_HTML}</div>
  <div class="result" id="result">
    <div class="lab">尚未选择</div>
    <div class="star">—</div>
    <p>点上方你的生肖，或点下表任一行，即得你所配的那一位本命星君。</p>
    <div class="hint">只按<b>生年地支</b>定，不看八字、不看生日、不分男女</div>
  </div>
  <div class="hd2" style="margin-top:40px">生肖 · 地支 · 星君 对照表</div>
  <table class="t">
    <tr><th>生肖</th><th>地支</th><th>本命星君</th><th>七元次第</th></tr>
    {STAR_ROWS}
  </table>

  <div class="hd2" style="margin-top:48px">定制 · 输入生辰，生成你的日课</div>
  <p class="dek" style="font-size:14.5px;margin-bottom:22px">填入生辰，程序替你算出年支、生肖与本命星君，核对无误后一键生成你的十二段实操方案（含启请、尊号、忏悔、回向的定制文句）。<b>只在本机计算，不上传、不留存。</b></p>
  <div class="form">
    <label class="fi"><span>称谓（选填 · 用于启请与回向）</span><input id="f-name" type="text" maxlength="12" placeholder="如：澄一"></label>
    <label class="fi"><span>公历出生年</span><input id="f-year" type="number" min="1900" max="2100" placeholder="如 2005" inputmode="numeric"></label>
    <label class="fi"><span>农历月（生辰之月）</span><select id="f-m"></select></label>
    <label class="fi"><span>农历日（生辰之日）</span><select id="f-d"></select></label>
    <label class="fi wide chk"><input id="f-lichun" type="checkbox"><span>生于立春前（约公历二月四日前）——年支算作上一年</span></label>
  </div>
  <div class="fbtn"><button id="b-confirm">确认信息</button><button id="b-clear" class="ghost">清空重填</button></div>
  <div class="confirm" id="confirm" hidden></div>
  <div class="plan" id="plan" hidden></div>
</div></section>

<section id="tan"><div class="wrap">
  <div class="sechead"><span class="num">01 · 立坛</span><h2>心坛六要</h2></div>
  <p class="dek">没有固定桌子、没有香炉、没有净水，都不碍。经许{S("随力建功")}，坛的本质是「一块划定的地方」加「一个定下来的时刻」，不是器物。</p>
  <div class="six">
    <div><dt>位</dt><dd>阳台一角，或书桌一端。铺一块素色布（深灰、藏青、米白皆可），四角压平。布一铺，此地即坛。</dd></div>
    <div><dt>向</dt><dd>面北。北斗在北方，{S("冥心望北极")}即是此意。若阳台朝南，侧身向北，不必挪桌。</dd></div>
    <div><dt>水</dt><dd>一只瓷杯，接自来水一杯，置布北端。以水代香；诵毕倒花盆或下水，杯口朝下扣放。</dd></div>
    <div><dt>香</dt><dd>暂缺即缺。不用电子香、香薰、假花——有形无实。经里穷人尚且只酌水献花，水已是具足。</dd></div>
    <div><dt>声</dt><dd>可出声，低而清，不必大。音量以自己听清字句为度；后段尊号可只动唇。</dd></div>
    <div><dt>时</dt><dd>早晨，天亮后为宜。定一个钟点，前后不差半小时；固定比早更重要。</dd></div>
  </div>
  <div class="cols" style="margin-top:40px">
    <div><h3>五条忌避</h3><p>一、坛不设在卧室床上、不设在卫生间一侧；诵时不卧、不跷脚、不半躺。<br>
    二、不边诵边刷手机；手机可作经本，但须静音、不开消息预览。<br>
    三、六戊日（戊子、戊寅、戊辰、戊午、戊申、戊戌）道门通例不朝真、不焚香诵经，撞上顺延一日，或当日只持尊号。<br>
    四、不与人争论经法；有人问，说「念会儿书」即可，不劝人、不炫感应。<br>
    五、不把这部经与其他法门的仪轨缝在一起：启请不混佛号，回向不混密咒。</p></div>
    <div><h3>为什么这样就算坛</h3><p>《北斗经》不重器物而重「依仪行道」：{S("严置坛场，转经斋醮，依仪行道，其福无边")}。「严置」是认真布置，不是贵重布置。<br>
    心坛的要害在一件事：<b>同一个地方、同一个方位、同一个时辰</b>。日子久了，你一铺布，心就自动收摄——这是坛真正的作用。</p></div>
  </div>
</div></section>

<section id="ci"><div class="wrap">
  <div class="sechead"><span class="num">02 · 次第</span><h2>十二段，一遍约二十五分钟</h2></div>
  <p class="dek">顺序不可倒。要减，宁减遍数，不减段——<b>段是骨架，遍数是血肉</b>。点开每段看「做什么、念什么、做对、做错」。</p>
  <p class="dek" style="font-size:14px;color:var(--mut)">前五段（三咒、开经赞、启请、宝诰、开经偈）属<b>科仪层</b>，不是经本：可念可减，<b>启请不可省</b>。第六段起才是经文本身。</p>
  <div class="steps">{STEP_HTML}</div>
</div></section>

<section id="ke"><div class="wrap">
  <div class="sechead"><span class="num">03 · 日课</span><h2>跟著计时走一遍</h2></div>
  <p class="dek">按下开始，它替你记十二段的时间。中断不必归零，按「下一段」跳过。念完收坛，顺手打卡。</p>
  <div class="clock">
    <div class="timer">
      <div class="hd2">本次功课</div>
      <div class="tbig" id="tbig">00:00</div>
      <div class="cur" id="cur">未开始</div>
      <div class="tbtn"><button id="go">开始</button><button id="next" class="ghost">下一段</button><button id="zero" class="ghost">归零</button></div>
      <div class="plist" id="plist" style="margin-top:24px"></div>
    </div>
    <div>
      <div class="stats">
        <div><div class="v" id="v1">0</div><div class="k">已记日数</div></div>
        <div><div class="v" id="v2">0</div><div class="k">连续日</div></div>
        <div><div class="v" id="v3">0</div><div class="k">累计分钟</div></div>
        <div><div class="v" id="v4">0</div><div class="k">今日分钟</div></div>
      </div>
      <div class="hd2" style="margin-top:30px">近四十九日</div>
      <div class="grid49" id="g49"></div>
      <div class="acts"><button id="punch">今日打卡</button><button id="exp">汇出记录</button><button id="clr">清空</button></div>
      <div class="note">记录只存在你自己的浏览器里（localStorage），不上传、不同步。换设备要重新开始；要留档就汇出 CSV。</div>
    </div>
  </div>
</div></section>

<section id="jing"><div class="wrap">
  <div class="sechead"><span class="num">04 · 经文</span><h2>全文 · 繁体照录</h2></div>
  <p class="dek">底本依《正统道藏》洞神部本文类一系，繁体照录，标点为本站所加。可切「通读」与「诵读本」——诵读本省去解厄二十四条与星君名录两段长文，只留骨架，供熟练后用。</p>
  <div class="readerbar">
    <div class="seg" id="view"><button class="on" data-v="full">通读</button><button data-v="read">诵读本</button></div>
    <span class="grow"></span>
    <span class="seglab">经文字形</span>
    <div class="seg" id="mode"><button class="on" data-m="t">繁（照录）</button><button data-m="s">简（转写）</button></div>
  </div>
  <div class="sutra">
    <div class="stitle">太上玄靈北斗本命延生真經</div>
    <div class="snote">一卷 · 道藏本为底 · 木刻本通校 · 校记见末页</div>
    {SUTRA}
    <div class="readfoot">凡例：正文繁体照录，段末小字为本站所加标注（如「科仪通行」「自撰」），非经本原有。咒末〔讳〕为字库缺字之代位，非改字。</div>
  </div>
</div></section>

<section id="shu"><div class="wrap">
  <div class="sechead"><span class="num">05 · 名相</span><h2>几个必须分清的名目</h2></div>
  <p class="dek">这几个词常被混用，混了就仪轨走歪。</p>
  <table class="t">
    <tr><th>名目</th><th>释</th><th>出处</th></tr>
    {TERM_HTML}
  </table>
</div></section>

<section id="wen"><div class="wrap">
  <div class="sechead"><span class="num">06 · 疑难</span><h2>十五个实际会碰上的问题</h2></div>
  <p class="dek">这些不是教义问答，是「真到那天该怎么办」的答案。</p>
  {FAQ_HTML}
</div></section>

<section id="ben"><div class="wrap">
  <div class="sechead"><span class="num">07 · 底本</span><h2>校勘说明与边界</h2></div>
  <div class="cols">
    <div>
      <h3>底本</h3>
      <p>《太上玄靈北斗本命延生真經》，依《正统道藏》洞神部本文类一系（清微藏书阁本）录文；今又以新见木刻本十七叶通校（以下称「刻本」），凡异文从刻本者八处、依刻本删六字、存疑一字，并与识典古籍点校本、道教香港青松观流通本互校。繁体照录，标点为本站所加。</p>
      <p>卷帙一卷。经末自述出于永寿元年正月七日，太上老君于玉局座授天师。</p>
      <h3 style="margin-top:26px">校记十四条</h3>
      <p>{XIAOJI_HTML}</p>
    </div>
    <div>
      <h3>缺字</h3>
      <p>咒末七元隐讳「魁〔諱〕〔諱〕䰢魓〔諱〕魒」刻本原有此七字，其中三字（CJK 扩展 B 区）现行字库无字形，故本站以〔讳〕代位，并注明「誊正时照经本描录」。此为留白，非错字，亦不作代造。</p>
      <h3 style="margin-top:26px">边界</h3>
      <p>本站为古籍整理与日课记录：不代授箓、不代上表、不作治病承诺、不售法物。所载科仪文（三净咒、开经赞、宝诰、开经偈）为通行本，非经本原文，已在段内标注；此标注只说明文献层级，不是判其不能念——净坛、启请、收摄皆正当用。</p>
      <h3 style="margin-top:26px">引用的分寸</h3>
      <p>站内标点与分段是编者所为，非古本原貌。凡作论文、著述引用，请依原刻本或权威点校本，勿以本站标点为校勘依据。</p>
    </div>
  </div>
</div></section>

<div class="wrap"><div class="tail">
  <div class="logo"><span class="seal"><i>澄</i><i>一</i></span>
    <div><b>澄一</b><span class="who">编 · 太上玄靈北斗本命延生真經 晨课</span></div></div>
  一日一遍，百日为期。不断，胜过多。<br>
  站内标点与分段为编者所加；引经请依底本。
</div></div>
"""

JS = """
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const STAR={"子":["北斗第一阳明贪狼太星君","子"],"丑":["北斗第二阴精巨门元星君","丑亥"],"亥":["北斗第二阴精巨门元星君","丑亥"],
"寅":["北斗第三真人禄存真星君","寅戌"],"戌":["北斗第三真人禄存真星君","寅戌"],"卯":["北斗第四玄冥文曲纽星君","卯酉"],"酉":["北斗第四玄冥文曲纽星君","卯酉"],
"辰":["北斗第五丹元廉贞纲星君","辰申"],"申":["北斗第五丹元廉贞纲星君","辰申"],"巳":["北斗第六北极武曲纪星君","巳未"],"未":["北斗第六北极武曲纪星君","巳未"],
"午":["北斗第七天关破军关星君","午"]};
function showStar(br){
  const st=STAR[br];
  const extra = '属'+st[1]+'。本命日取农历生辰，或与生年干支相同之日。';
  $("#result").innerHTML = '<div class="lab">属 '+br+' · 本命</div><div class="star">'+st[0]+'</div><p>'+extra
    +'日课称尊号即称这一位，二十一遍；七元同称是「通礼」，另说。</p>'
    +'<div class="hint">本命日 <b>农历生辰</b> · 一年一度，须自诵一卷</div>';
}
$$(".zod button").forEach(b=>b.onclick=()=>{
  $$(".zod button").forEach(x=>x.classList.remove("sel")); b.classList.add("sel"); showStar(b.dataset.z);
  $$("table.t tr").forEach(tr=>tr.style.background="");
});
$$("table.t tr").forEach(tr=>{ if(tr.children.length<4) return; tr.style.cursor="pointer";
  tr.onclick=()=>{ $$("table.t tr").forEach(x=>x.style.background=""); tr.style.background="var(--paper2)";
    showStar(tr.children[1].textContent.slice(0,1)); };
});

// 繁简
$$("#mode button").forEach(b=>b.onclick=()=>{
  $$("#mode button").forEach(x=>x.classList.remove("on")); b.classList.add("on");
  document.body.dataset.mode = b.dataset.m=="s" ? "s" : "t";
});
// 字号
let fs=17;
$$(".fs button").forEach(b=>b.onclick=()=>{
  fs=Math.max(13,Math.min(22,fs+Number(b.dataset.f)));
  document.documentElement.style.setProperty("--fz",(fs/17).toFixed(2));
});
// 通读 / 诵读本
$$("#view button").forEach(b=>b.onclick=()=>{
  $$("#view button").forEach(x=>x.classList.remove("on")); b.classList.add("on");
  document.body.classList.toggle("reader", b.dataset.v=="read");
});
// 次第展开
$$(".step>button").forEach(b=>b.onclick=()=>b.parentNode.classList.toggle("open"));

// 计时
const STEPS = __STEPS__;
const SEG = __SEG__;
const pad=n=>String(n).padStart(2,"0"), mmss=s=>pad(Math.floor(s/60))+":"+pad(s%60);
let st={i:0,total:0,seg:0,run:false,arr:[]};
let timer=null;
function draw(){
  $("#plist").innerHTML = SEG.map((s,k)=>{
    const done=k<st.i, now=k===st.i && st.i<SEG.length;
    const act = done? mmss(st.arr[k]) : (now? mmss(st.seg) : "");
    return '<div class="pr'+(done?' done':'')+(now?' now':'')+'"><span class="box">'+(done?'✓':'')+'</span><span>'+s[0]+' '+s[1]+'</span><span class="pmin">'+act+' / '+s[2]+'分</span></div>';
  }).join("");
  $("#tbig").textContent = mmss(st.total);
  $("#cur").textContent = st.i>=SEG.length ? "十二段已走完 · 记得收坛" :
     (st.run? "第 "+(st.i+1)+" 段 · "+SEG[st.i][1] : (st.total? "已暂停" : "未开始"));
}
$("#go").onclick=()=>{
  if(st.i>=SEG.length) return;
  st.run=!st.run; $("#go").textContent = st.run? "暂停":"继续";
  clearInterval(timer); if(st.run) timer=setInterval(()=>{st.total++;st.seg++;draw();},1000);
  draw();
};
$$(".pr").forEach(p=>p.onclick=()=>{});
$("#next").onclick=()=>{
  if(st.i>=SEG.length) return;
  st.arr[st.i]=st.seg; st.seg=0; st.i++;
  if(st.i>=SEG.length){ clearInterval(timer); st.run=false; $("#go").textContent="开始"; $("#go").disabled=true; }
  draw();
};
$("#zero").onclick=()=>{ clearInterval(timer); st={i:0,total:0,seg:0,run:false,arr:[]}; $("#go").disabled=false; $("#go").textContent="开始"; draw(); };

// ===== 定制：生辰 → 本命星君 → 实操方案 =====
const TG=["甲","乙","丙","丁","戊","己","庚","辛","壬","癸"], DZ=["子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"];
const ZAN={"子":"鼠","丑":"牛","寅":"虎","卯":"兔","辰":"龙","巳":"蛇","午":"马","未":"羊","申":"猴","酉":"鸡","戌":"狗","亥":"猪"};
const FULLT=__FULLT__;
const FULL={1:"北斗第一阳明贪狼太星君",2:"北斗第二阴精巨门元星君",3:"北斗第三真人禄存真星君",
4:"北斗第四玄冥文曲纽星君",5:"北斗第五丹元廉贞纲星君",6:"北斗第六北极武曲纪星君",7:"北斗第七天关破军关星君"};
const SHORT={1:"贪狼",2:"巨门",3:"禄存",4:"文曲",5:"廉贞",6:"武曲",7:"破军"};
const SHORTT={1:"貪狼",2:"巨門",3:"祿存",4:"文曲",5:"廉貞",6:"武曲",7:"破軍"};
const ORD={1:"第一",2:"第二",3:"第三",4:"第四",5:"第五",6:"第六",7:"第七"};
function starIdx(dz){
  if(dz==="子") return 1; if(dz==="丑"||dz==="亥") return 2; if(dz==="寅"||dz==="戌") return 3;
  if(dz==="卯"||dz==="酉") return 4; if(dz==="辰"||dz==="申") return 5; if(dz==="巳"||dz==="未") return 6;
  if(dz==="午") return 7; return 0;
}
const LM=["正月","二月","三月","四月","五月","六月","七月","八月","九月","十月","冬月","腊月"];
const LD=["初一","初二","初三","初四","初五","初六","初七","初八","初九","初十","十一","十二","十三","十四","十五",
"十六","十七","十八","十九","二十","廿一","廿二","廿三","廿四","廿五","廿六","廿七","廿八","廿九","三十"];
$("#f-m").innerHTML = LM.map((v,i)=>`<option value="${i+1}">${v}</option>`).join("");
$("#f-d").innerHTML = LD.map((v,i)=>`<option value="${i+1}">${v}</option>`).join("");

let PICK=null;
$("#b-confirm").onclick=()=>{
  const y=parseInt($("#f-year").value,10);
  if(!y||y<1900||y>2100){ alert("请填入 1900–2100 之间的公历出生年。"); $("#f-year").focus(); return; }
  const lc=$("#f-lichun").checked, base=lc?y-1:y;
  const tg=TG[((base-4)%10+10)%10], dz=DZ[((base-4)%12+12)%12];
  const idx=starIdx(dz), name=$("#f-name").value.trim();
  const m=Number($("#f-m").value), d=Number($("#f-d").value);
  PICK={y,lc,base,gz:tg+dz,dz,idx,name,m,d,day:`农历${LM[m-1]}${LD[d-1]}`};
  const c=$("#confirm"); c.hidden=false;
  c.innerHTML = `<div class="hd2">请核对 · 生成前最后确认</div>
  <div class="rows">
    <div class="r">生年干支<b>${tg}${dz}年${lc?"（立春前，计作"+(y-1)+"年）":""}</b></div>
    <div class="r">生肖<b>${ZAN[dz]}</b></div>
    <div class="r">本命星君（${ORD[idx]}）<b class="hi">${FULL[idx]}</b></div>
    <div class="r">本命日<b>农历${LM[m-1]}${LD[d-1]}</b></div>
    <div class="r">称谓<b>${name||"—"}</b></div>
    <div class="r">称念遍数<b>尊号二十一遍 · 正文一遍 · 呪七遍</b></div>
  </div>
  <div class="fbtn"><button id="b-go">生成实操方案</button><button id="b-edit" class="ghost">修改</button></div>`;
  $("#b-edit").onclick=()=>{ c.hidden=true; $("#plan").hidden=true; };
  $("#b-go").onclick=gen;
  showStar(dz);
  const h=$("#result .hint"); if(h) h.innerHTML="本命日 <b>"+PICK.day+"</b> · 一年一度，须自诵一卷";
  c.scrollIntoView({behavior:"smooth",block:"center"});
};

function fillTok(s,v){ return s.replace(/\{名2\}/g,v.name||"自身").replace(/\{名\}/g,v.name)
  .replace(/\{星\}/g,v.full).replace(/\{簡\}|\{简\}/g,v.short).replace(/\{日\}/g,v.day)
  .replace("弟子"+(v.name||"")+"自","弟子"+(v.name||"")+(v.name?"，":"")+"自"); }
function gen(){
  if(!PICK) return;
  const v={name:PICK.name, full:FULL[PICK.idx], short:SHORT[PICK.idx], day:PICK.day};
  const vt={name:PICK.name, full:FULLT[PICK.idx], short:SHORTT[PICK.idx], day:PICK.day};
  const p=$("#plan"); p.hidden=false;
  const steps = STEPS.map((s,k)=>{
    let say="";
    if(s.say){ const tx = document.body.dataset.mode==="s"? (s.say[2]||s.say[1]) : s.say[1];
      say=`<div class="say"><span class="wm">念 · ${s.say[0]}</span>${fillTok(tx,vt)}</div>`; }
    return `<div class="pstep"><div class="pt"><em>${s.n}</em>${s.t}<small>约${s.m}分</small></div>
      <p>${fillTok(s.do,v)}</p>${say}<p class="src">出处 · ${s.src}</p></div>`;
  }).join("");
  p.innerHTML = `<div class="ph-head"><h3>${PICK.gz}年生 · 本命${v.full}</h3>
    <p><b>本命日</b>${v.day}（一年一度，须自诵一卷）　<b>每日</b>正文一遍 · 北斗咒七遍 · 尊号二十一遍<br>
    <b>称谓</b>${v.name||"（未填，文句作「弟子」）"}　<b>坛</b>素布一块、清水一杯，面北</p></div>
    ${steps}
    <div class="acts"><button id="b-copy">复制全文</button><button id="b-print">列印这一页</button></div>`;
  $("#b-copy").onclick=()=>{
    const ONE=String.fromCharCode(10), TWO=String.fromCharCode(10,10);
    let t=PICK.gz+"年生 · 本命"+v.full+ONE+"本命日 "+v.day+ONE+"每日：正文一遍、北斗咒七遍、尊号二十一遍"+TWO;
    STEPS.forEach(s=>{
      t += s.n+" "+s.t+"（约"+s.m+"分）"+ONE+fillTok(s.do,v)+ONE;
      if(s.say){ const tx = document.body.dataset.mode==="s"? (s.say[2]||s.say[1]) : s.say[1];
        t += "念："+fillTok(tx,vt)+ONE; }
      t += ONE;
    });
    navigator.clipboard.writeText(t).then(()=>{$("#b-copy").textContent="已复制";setTimeout(()=>$("#b-copy").textContent="复制全文",1600);})
      .catch(()=>{ alert("此环境不允许自动复制，请长按选取文字。"); });
  };
  $("#b-print").onclick=()=>window.print();
  p.scrollIntoView({behavior:"smooth",block:"start"});
}
$("#b-clear").onclick=()=>{ $("#f-year").value=""; $("#f-name").value=""; $("#f-lichun").checked=false;
  $("#confirm").hidden=true; $("#plan").hidden=true; PICK=null; };

// 记录
const KEY="bdj_rec_v1";
const load=()=>{try{return JSON.parse(localStorage.getItem(KEY))||{}}catch(e){return{}}};
const save=r=>localStorage.setItem(KEY,JSON.stringify(r));
const ds=d=>d.getFullYear()+"-"+pad(d.getMonth()+1)+"-"+pad(d.getDate());
function drawer(){
  const r=load(); let g="";
  for(let k=48;k>=0;k--){
    const d=new Date(); d.setDate(d.getDate()-k); const key=ds(d);
    const f=r[key]? " f":"", td=(k===0?" today":"");
    g += '<div class="c49'+f+td+'" title="'+key+(r[key]?' · '+Math.round(r[key]/60)+'分':'')+'">'+d.getDate()+'</div>';
  }
  $("#g49").innerHTML=g;
  const keys=Object.keys(r);
  let streak=0;
  for(let k=0;k<500;k++){ const d=new Date(); d.setDate(d.getDate()-k); if(r[ds(d)]) streak++; else if(k>0) break; }
  const tot=keys.reduce((a,k)=>a+r[k],0);
  $("#v1").textContent=keys.length; $("#v2").textContent=streak;
  $("#v3").textContent=Math.round(tot/60);
  $("#v4").textContent=Math.round((r[ds(new Date())]||0)/60);
}
$("#punch").onclick=()=>{
  const r=load(), today=ds(new Date()); const v = st.total>0? st.total : 1500;
  r[today]=Math.max(r[today]||0, v); save(r); drawer();
  $("#punch").textContent="已记"; setTimeout(()=>$("#punch").textContent="今日打卡",1600);
};
$("#exp").onclick=()=>{
  const r=load(); let csv="date,seconds,minutes\\n";
  Object.keys(r).sort().forEach(k=>{ csv+=k+","+r[k]+","+(r[k]/60).toFixed(1)+"\\n"; });
  const a=document.createElement("a");
  a.href=URL.createObjectURL(new Blob([csv],{type:"text/csv;charset=utf-8"}));
  a.download="北斗经日课记录.csv"; a.click();
};
$("#clr").onclick=()=>{ if(confirm("清空全部记录？此举不可复原。")){ localStorage.removeItem(KEY); drawer(); } };
draw(); drawer();
"""

EXTRA = """
.form{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:16px;
  border:1px solid var(--line);background:#fffdf7;padding:24px 24px 22px}
.fi{display:flex;flex-direction:column;gap:7px;font-family:var(--sans);font-size:11.5px;
  letter-spacing:.1em;color:var(--mut)}
.fi.wide{grid-column:1/-1;flex-direction:row;align-items:center;gap:10px;letter-spacing:.04em}
.fi input[type=text],.fi input[type=number],.fi select{font-family:var(--serif);font-size:16px;
  color:var(--ink);background:#fff;border:1px solid var(--line2);padding:9px 11px;border-radius:2px;outline:none}
.fi input:focus,.fi select:focus{border-color:var(--red)}
.fbtn{display:flex;gap:12px;margin-top:18px}
.fbtn button{border:1px solid var(--ink);background:var(--ink);color:var(--paper);padding:11px 26px;
  font-family:var(--sans);font-size:13px;letter-spacing:.14em;cursor:pointer;border-radius:2px}
.fbtn button.ghost{background:transparent;color:var(--ink2);border-color:var(--line2)}
.confirm{margin-top:26px;border:1px solid var(--red);background:#fffdf6;padding:26px 28px}
.confirm .rows{display:grid;grid-template-columns:1fr 1fr;gap:14px 26px;margin:6px 0 18px}
.confirm .r{font-family:var(--sans);font-size:12px;color:var(--mut);letter-spacing:.08em}
.confirm .r b{display:block;font-family:var(--serif);font-size:19px;color:var(--ink);letter-spacing:.04em;margin-top:4px;font-weight:400}
.confirm .r b.hi{color:var(--red)}
.plan{margin-top:30px;border:1px solid var(--line);background:#fffdf7;padding:32px 34px}
.plan .ph-head{border-bottom:1px solid var(--line);padding-bottom:20px;margin-bottom:22px}
.plan .ph-head h3{font-family:var(--serif);font-size:24px;font-weight:600;color:var(--red);letter-spacing:.05em;margin-bottom:10px}
.plan .ph-head p{font-family:var(--sans);font-size:12.5px;color:var(--ink2);line-height:2;letter-spacing:.04em}
.plan .ph-head p b{color:var(--ink)}
.pstep{padding:15px 0;border-bottom:1px dotted var(--line2)}
.pstep .pt{font-size:17px;color:var(--ink);margin-bottom:8px}
.pstep .pt em{font-style:normal;font-family:var(--sans);font-size:12px;color:var(--red);letter-spacing:.14em;margin-right:10px}
.pstep .pt small{font-family:var(--sans);font-size:11.5px;color:var(--mut);margin-left:8px}
.pstep p{font-size:14px;color:var(--ink2);line-height:1.95}
.pstep .say{margin:10px 0;font-size:15.5px}
.plan .acts{margin-top:20px}

.logo{display:flex;align-items:center;gap:16px;margin-bottom:20px}
.seal{width:54px;height:54px;background:var(--red);color:#fffbf2;flex:none;display:grid;
  place-items:center;grid-auto-rows:min-content;padding:6px 0;border-radius:2px;
  box-shadow:0 1px 0 rgba(0,0,0,.08)}
.seal i{font-style:normal;font-family:var(--serif);font-size:19px;line-height:1.25;letter-spacing:.06em}
.logo b{display:block;font-family:var(--serif);font-size:19px;letter-spacing:.22em;color:var(--ink)}
.logo .who{display:block;font-family:var(--sans);font-size:11.5px;letter-spacing:.1em;color:var(--mut);margin-top:6px}

.nav .inner{min-width:0}
.navlinks{min-width:0}
.brand{flex:none}
.clock,.clock>*,.timer,.stats,.plist,.pr{min-width:0}
.timer{width:100%;max-width:100%}
.stats{max-width:100%}
.pr span{min-width:0}
.plist{overflow:hidden}
.seg,.fs{flex:none}
.step.open .st{color:var(--red)}
.step.open{background:#fffdf6}
table.t td.sc{font-family:var(--sans);font-size:11.5px;color:var(--mut);width:132px}
.c49{color:#8f8571}
.grid49{grid-template-columns:repeat(auto-fill,minmax(40px,1fr));max-width:520px}
body.reader #e24,body.reader #stars{display:none}
.pr{cursor:default}
table.t td{vertical-align:top}
"""

def write_site(out="index.html"):
    sjson = json.dumps([{"n":s["n"],"t":Z(s["t"]),"d":Z(s["d"]),"m":s["m"],"do":Z(s["do"]),
        "say":([s["say"][0], conv.tr(s["say"][1]), s["say"][1]] if s["say"] else None),
        "right":Z(s["right"]),"wrong":Z(s["wrong"]),"src":Z(s["src"])} for s in STEPS], ensure_ascii=False)
    fult = "{" + ",".join('%d:"%s"' % (i+1, n) for i,(n,_) in enumerate(STARS)) + "}"
    j = JS.replace("__FULLT__", fult).replace("__STEPS__", sjson).replace("__SEG__", "[" + ",".join('["%s","%s",%d]' % (s["n"], Z(s["t"]), s["m"]) for s in STEPS) + "]")
    html = ("<!doctype html><html lang='zh-Hans'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<title>太上玄靈北斗本命延生真經 · 晨課</title>"
            "<meta name='description' content='北斗本命經的日課實操站：認星、立壇、十二段次第、計時、記錄、全文、校記。'>"
            "<style>" + CSS + EXTRA + "</style></head><body data-mode='t'>" + BODY +
            "<script>" + j + "</script></body></html>")
    path = os.path.join(OUTDIR, out)
    os.makedirs(OUTDIR, exist_ok=True)
    open(path, "w").write(html)
    return path

if __name__ == "__main__":
    print(write_site())
