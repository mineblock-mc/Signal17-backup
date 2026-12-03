"""Rebuild the directly openable index.html. Uses only the Python standard library."""
from html import escape
from pathlib import Path
from base64 import b64encode
import json

ROOT = Path(__file__).resolve().parents[1]


def bi(en, zh):
    return f'<span class="en" lang="en">{en}</span><span class="zh" lang="zh-Hans">{zh}</span>'


def row(en, zh):
    return f'<span class="pair">{bi(en, zh)}</span>'


def prose(en, zh):
    return f'<div class="prose"><p class="en" lang="en">{en}</p><p class="zh" lang="zh-Hans">{zh}</p></div>'


def icon(name):
    return f'<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'


def h(tag, en, zh):
    return f'<{tag} class="paired-heading">{bi(en, zh)}</{tag}>'


def ref(n):
    return f'<sup><a href="#ref-{n}" aria-label="Source {n} / 资料 {n}">[{n}]</a></sup>'


def link(url, en, zh):
    return f'<a class="text-link" href="{escape(url, quote=True)}">{row(en, zh)} {icon("arrow")}</a>'


def ext(url, text, lang):
    return f'<a lang="{lang}" href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{text} {icon("external")}</a>'


icons = {
    "arrow": '<path d="M4 12h15m-6-6 6 6-6 6"/>',
    "back": '<path d="M20 12H5m6 6-6-6 6-6"/>',
    "external": '<path d="M6 18 18 6M7 6h11v11"/>',
    "down": '<path d="m7 10 5 5 5-5"/>',
    "globe": '<circle cx="12" cy="12" r="8.7"/><ellipse cx="12" cy="12" rx="3.7" ry="8.7"/><path d="M3.5 12h17"/>',
    "play": '<circle cx="12" cy="12" r="9.2"/><path d="m10 8 6.2 4-6.2 4Z" fill="currentColor" stroke="none"/>',
    "check": '<path d="m4.8 12.4 4.4 4.4 10-10.5"/>',
    "book": '<path d="M3 5q4-1.5 9 1 5-2.5 9-1v13q-4-1-9 1-5-2-9-1zm9 1v13"/>',
    "sources": '<path d="M7 3h9l4 4v13H7zm9 0v5h4M4 7v15m6-10h7m-7 4h5"/>',
    "expand": '<path d="M4 10V4h6m4 0h6v6m0 4v6h-6m-4 0H4v-6"/>',
    "sound": '<path d="M3 10v4m4-8v12m5-15v18m5-15v12m4-9v6"/>',
    "download": '<path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/>',
    "reset": '<path d="M4 10a8 8 0 1 1 .8 7M4 4v6h6"/>',
    "copy": '<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M15 8V3H3v13h5"/>',
    "tickbox": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="m7 12 3.6 3.7L17 8.5"/>',
    "tip": '<circle cx="12" cy="12" r="9"/><path d="M12 10v6m0-10v.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/>',
    "mic": '<rect x="9" y="2" width="6" height="13" rx="3"/><path d="M5 10v2a7 7 0 0 0 14 0v-2m-7 9v3m-4 0h8"/>',
}
sprite = '<svg class="svg-library" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"><defs>' + ''.join(
    f'<symbol id="i-{name}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{shape}</symbol>'
    for name, shape in icons.items()) + '</defs></svg>'

chapters = [
    ("why", "Why it matters", "为何重要", "Emotion", "情感", "A pickup gate, a missing date and the families behind the messages.", "从校门和日期的变化，看见消息另一端的家庭。"),
    ("facts", "Know the facts", "了解事实", "Authority", "权威", "What the convention says and where to look for an original.", "了解公约原文，找到消息的出处。"),
    ("practice", "Try it yourself", "亲自试一试", "Logic", "理性", "Three made-up school notices land in your chat. Choose what to do next for each one.", "群里来了三条模拟校讯。请为每条消息选出下一步做法。"),
    ("action", "What you can do", "你可以做什么", "Inspiration", "激励", "Make a checking habit that a child and an adult can use together.", "用一份清单，和家人一起养成核实习惯。"),
]

brand = f'''<a class="brand" href="#home" aria-label="Signal 17, home / 校园信号站首页">
<img src="assets/station-mark.svg" width="39" height="39" alt=""><span class="wordmark" lang="en">Signal 17</span>
<span class="brand-zh zh" lang="zh-Hans">校园信号站</span></a>'''
nav = ''.join(f'<a data-nav="{name}" href="#{name}">{row(en, zh)}</a>' for name, en, zh in (
    ("home", "Home", "首页"), ("guide", "Field guide", "指南"), ("sources", "Sources", "来源")))

covers = ''.join(f'''<a class="chapter-cover book-{key}" href="#{key}">
  <div class="cover-art"><span class="folio" aria-hidden="true">0{i}</span><img src="assets/{key}.svg" alt="" width="176" height="108"></div>
  <div class="cover-title"><div>{h("h3", en, zh)}</div>{icon("arrow")}</div>
</a>''' for i, (key, en, zh, *_) in enumerate(chapters, 1))

side_links = ''.join(f'<a href="#{key}" data-side="{key}"><span class="side-number">0{i}</span><span class="stack">{bi(en, zh)}</span></a>'
                     for i, (key, en, zh, *_) in enumerate(chapters, 1))
side_links += f'<a href="#sources" data-side="sources"><span class="side-number">05</span><span class="stack">{bi("Sources", "资料来源")}</span></a>'


def return_link():
    return f'<a class="back-link" href="#guide">{icon("back")}{row("Field guide", "行动指南")}</a>'


def chapter_head(index):
    key, en, zh, appeal, cn_appeal, intro, cn_intro = chapters[index]
    return f'''{return_link()}<div class="chapter-head book-{key}">
    <div>{h("h1", en, zh)}<p class="appeal">{row(appeal + " appeal", cn_appeal + "诉求")}</p></div>
    <img src="assets/{key}.svg" alt="" width="176" height="108"></div>{prose(intro, cn_intro)}'''


def onward(to, en, zh):
    return f'<div class="onward">{return_link()}<a class="primary" href="#{to}">{row(en, zh)}{icon("arrow")}</a></div>'


def example(en, zh, body_en, body_zh, level="h3"):
    return f'<div class="example">{h(level, en, zh)}{prose(body_en, body_zh)}</div>'


def detail(en, zh, answer_en, answer_zh, n, opened=False):
    return f'''<details class="answer"{' open' if opened else ''}><summary><span class="stack">{bi(en, zh)}</span>{icon("down")}</summary>
    {prose(answer_en + ref(n), answer_zh + ref(n))}</details>'''


home = f'''<section id="home" data-page class="active-page" aria-labelledby="campaign-title">
<div class="hero wrap"><div class="hero-type">
  <h1 id="campaign-title"><span class="en" lang="en">Check before<br>you share.</span><span class="zh" lang="zh-Hans">转发前，先核实。</span></h1>
  {prose("That screenshot in the family chat might be yesterday’s plan. Check the latest school notice before you pass it on.", "家长群里的截图可能还是昨天的安排。转发之前，先核对学校的最新通知。")}
  <div class="hero-actions"><a class="primary" href="#guide">{row("Open guide", "阅读指南")}{icon("arrow")}</a>
  <a class="film-link" href="#film">{icon("play")}{row("Watch film", "看短片")}</a></div>
</div>
<figure class="hero-print"><a href="#poster" class="print-link" aria-label="View the original campaign poster / 查看原创倡导海报">
  <img src="assets/campaign-poster.svg" alt="A school megaphone beside a notice with its date highlighted. 校讯、醒目标出的日期和校园喇叭。" width="660" height="452" fetchpriority="high"></a>
  <figcaption><span class="fig-number">Fig. 01</span><span class="caption-text">{row("Article 17 campaign poster", "第17条倡导海报")}</span><a class="enlarge" href="#poster" aria-label="Enlarge poster / 放大海报">{icon("expand")}</a></figcaption>
</figure></div>
<div class="guide-band"><section class="wrap guide" id="guide" aria-labelledby="guide-title">
  <div class="guide-heading"><div><div class="guide-glyph" aria-hidden="true">{icon("book")}</div><h2 id="guide-title">{bi("The field guide", "行动指南")}</h2></div>
  <span class="guide-count">{row("Four chapters", "共四章")}</span></div>
  <div class="chapter-shelf">{covers}</div>
  <a class="source-strip" href="#sources"><span>{icon("sources")}{row("Sources & credits", "资料与创作来源")}</span>{icon("arrow")}</a>
</section></div>
<div class="rights-strip wrap"><span class="station-bug">{icon("sound")}<b>17</b></span><div>{h("h2","The right to information","儿童获取信息的权利")}
{prose("Article 17 of the Convention on the Rights of the Child is the starting point for this family guide.", "这份家庭指南从《儿童权利公约》第 17 条出发。")}</div>
{link("#why","Read why","了解缘由")}</div>
</section>'''

why = f'''<section id="why" data-page>{chapter_head(0)}
{h("h2","The child waiting at the gate","在校门口等待的孩子")}
{prose("Imagine being the last child at the east gate while your family waits at the north gate. Both of you followed a message. Only one of you saw the update.", "想象一下：你成了东门最后一个等候的孩子，而家人在北门等你。你们都按消息行事，却只有一方看到了更新。")}
{h("h2","Where Article 17 fits","这与第 17 条有什么关系？")}
{prose("Article 17 recognises the important role of the media and asks states to ensure children can get information from a range of national and international sources. It gives particular attention to material that supports children’s well-being. It also asks states to encourage the media to consider the language needs of children from minority or Indigenous groups." + ref(1),
"第 17 条确认大众传播媒介的重要作用，并要求缔约国确保儿童能从多种国内和国际来源获得信息。它特别重视有益于儿童福祉的资料。它还要求缔约国鼓励媒体关注少数群体或原住民儿童的语言需要。" + ref(1))}
{prose("A school notice is one everyday place to put that idea to work. Sharing a current, understandable notice helps a child act on useful information. Checking a screenshot is our campaign’s practical suggestion; it is not a rule quoted from the convention.", "学校通知就是一个贴近日常生活的例子。分享最新、易懂的通知，能让孩子用得上有益的信息。“转发前核实截图”是本次倡导的做法，不是公约的原文规定。")}
{h("h2","Two everyday mix-ups","两件日常小事")}
<div class="examples">{example("The pickup gate", "放学接送", "An old photo says “north gate.” Today’s school notice moves pickup to the east gate. A parent checks the date and sends the current link, so the child knows where to meet.", "旧照片写着“北门”，今天的通知改为东门接送。家长核对日期，发出最新链接，孩子就知道该在哪里等候。")}
{example("The library trip", "图书馆参观", "A forwarded packing list leaves out the new return time. Reading the full trip letter together lets a family arrange the journey home.", "转发的物品清单漏掉了新的返校时间。全家一起阅读完整的活动通知，才能安排好回家行程。")}</div>
<a class="poster-inset" href="#poster"><img src="assets/campaign-poster.svg" alt="" width="166" height="114" loading="lazy"><span>{h("h3","A poster for the noticeboard","把这张海报贴到布告栏")}<span class="text-link">{row("Open the original poster","查看原创海报")}{icon("arrow")}</span></span></a>
{onward("facts","Know the facts","了解事实")}</section>'''

calendar_entry = "https://www.schools.nyc.gov/calendar/contentdetails/2026/12/24/default-calendar/winter-recess-schools-closed"
mini_route = "".join(f'<li>{icon(glyph)}<span class="stack">{bi(en, zh)}</span></li>' for glyph, en, zh in [
    ("sources", "Find the original", "找到原文"), ("clock", "Check the date", "核对日期"), ("external", "Share the link", "分享链接")])
facts = f'''<section id="facts" data-page>{chapter_head(1)}
{h("h2","Three questions to ask","先问三个问题")}
{detail("Who is responsible for access to information?", "谁有责任保障儿童获取信息？", "The convention addresses states. Article 17 asks them to ensure access to varied sources and encourage material that supports children’s well-being. It does not make children responsible for policing the group chat.", "公约规定的是缔约国的责任。第 17 条要求保障多元信息来源，并鼓励提供有益于儿童福祉的资料；它没有要求孩子监督群聊。", 1, True)}
{detail("Why go beyond the screenshot?", "为什么还要找截图之外的原文？", "A crop can leave out the sender, date or correction. In SIFT, Mike Caulfield recommends tracing a claim or image back to its original context. For a school update, open the whole notice from the school’s own channel.", "裁剪可能会删去发布者、日期或更正说明。在 SIFT 核查法中，迈克·考尔菲尔德建议追溯说法或图像的原始语境。遇到校讯，就到学校自己的渠道打开完整通知。", 2)}
{detail("Which date matters on a school calendar?", "学校日历上该核对哪个日期？", "Match the school year and the event date, then look for a later school announcement about that event. NYC Public Schools publishes calendars by school year: a page can be genuine and still describe a different year.", "先核对学年和活动日期，再看学校是否对同一活动发布了后续通知。纽约市公立学校按学年发布日历：一张日历可以是真的，却属于另一个学年。", 3)}
{h("h2","Compare the source with the copy","把原始来源和副本放在一起")}
<div class="example" id="calendar-comparison">{h("h3","A school calendar and its crop","学校日历与裁剪副本")}
{prose("Compare this NYC Public Schools entry with a teaching crop of the same entry. What can the original tell you that the crop cannot?" + ref(3),
"对照纽约市公立学校的这条日历记录，以及据此制作的裁剪示例。哪条信息在原文中能找到，在副本里却看不到？" + ref(3))}
<div class="calendar-pair">
  <figure class="calendar-original"><figcaption>{row("Published entry","原文摘录")}</figcaption>
  <blockquote cite="{calendar_entry}"><div class="date-line stack">{bi("Thu, Dec 24, 2026–Fri, Jan 01, 2027","2026年12月24日（周四）至2027年1月1日（周五）")}</div>
  <div class="stack">{bi("Winter Recess, schools closed","寒假，学校放假")}</div></blockquote></figure>
  <figure class="calendar-crop"><figcaption>{row("Teaching crop","教学裁剪示例")}</figcaption>
  <blockquote><div class="stack">{bi("Winter Recess, schools closed","寒假，学校放假")}</div></blockquote></figure>
</div>
<details class="compare-key"><summary>{row("See what’s missing","看看少了什么")}</summary>
{prose("The crop has lost both dates, including the years. You cannot tell which winter it refers to. Open the dated entry before making plans.", "副本丢失了起止日期，连年份也没了。只看副本，无法判断是哪一年的寒假。先打开带日期的原文，再安排行程。")}</details>
<a class="text-link" href="{calendar_entry}" target="_blank" rel="noopener">{row("Open the calendar entry","打开日历原文")}{icon("external")}</a></div>
{example("A live weather warning and yesterday’s map", "当前天气预警与昨天的地图", "The UK Met Office warnings page lets readers select a day and view affected areas. A saved map cannot reflect a later update. Check the current warning for your area, then check the school’s own decision about a trip." + ref(4), "英国气象局预警页面可以按日期和地区查看信息。已保存的地图不会随预警更新。先查看所在地区的当前预警，再核对学校对出行的具体安排。" + ref(4))}
<figure class="infographic" id="infographic"><img src="assets/check-route.svg" width="750" height="194" alt="Find the original, check the date, share the link. 找到原文，核对日期，分享链接。" loading="lazy">
<ol class="route-steps" role="list">{mini_route}</ol>
<figcaption><span class="fig-number">Fig. 02</span>{row("The notice check","校讯核实路线")}<a href="assets/check-route.svg" download aria-label="Download infographic / 下载信息图">{icon("download")}</a></figcaption></figure>
{onward("practice","Try it yourself","亲自试一试")}</section>'''

scenarios = [
    ("The undated screenshot", "没有日期的截图", "A friend sends a photo that says “Friday pickup: north gate.” The top of the notice is missing. Which move gives you useful evidence?", "朋友发来的照片写着“周五到北门接孩子”，却没有通知的上半部分。哪个做法能找到可靠依据？",
     [("Forward it before people leave.", "趁大家还没出门赶紧转发。"), ("Open the school’s current pickup notice.", "打开学校当前的接送通知。"), ("Count how many people have shared it.", "看看有多少人转发了。")], 1,
     [("Speed doesn’t restore the missing date.", "转发得快，找不回缺失的日期。"), ("The school notice gives you the event date and the gate together.", "学校通知把活动日期和校门写在一起，可以一并核对。"), ("Many copies can come from the same old photo.", "很多次转发也可能都来自同一张旧照片。")]),
    ("Sent today, written when?", "今天发的，哪天写的？", "A message received this morning says the book fair closes at noon. The image itself has last year’s date. What would you use for this year’s trip?", "今早收到的消息说书展中午结束，但图片标的是去年的日期。今年去书展，该依据什么？",
     [("This morning’s message time.", "消息今早的发送时间。"), ("The fact that the school logo looks right.", "看起来没问题的校徽。"), ("This year’s event notice on the school channel.", "学校官方渠道上今年的活动通知。")], 2,
     [("The chat timestamp dates the forward, not the event.", "聊天时间只表示何时转发，不表示活动是哪一天。"), ("A genuine logo can appear on an out-of-date notice.", "真正的校徽也会出现在过期通知上。"), ("The year and the event must match. Use the closing time on that notice.", "学年和活动都要相符，再按当期通知上的结束时间安排行程。")]),
    ("Two versions, two rooms", "两种语言，两个地点", "The English trip letter says “hall.” The Chinese version says “library.” Neither shows a later update. What should the family share?", "英文活动通知写着“礼堂”，中文版却说“图书馆”。两份都没有后续更新说明。家人该分享什么？",
     [("Ask the office, then share its clarified notice.", "先向校方询问，再分享澄清后的通知。"), ("Choose the version more people liked.", "采用点赞较多的那个版本。"), ("Send a guess so nobody has to wait.", "先猜一个地点，免得大家等。")], 0,
     [("Neither language is automatically more current. Ask for the confirmed room in both languages.", "哪种语言都不一定更新。请校方确认地点，并用两种语言说明。"), ("Likes do not resolve a disagreement between two originals.", "点赞数不能解开两份原文之间的矛盾。"), ("Guessing leaves someone waiting in the wrong place.", "猜测可能会让人在错误的地点等候。")]),
]

questions = []
for i, (en, zh, q, cq, choices, right, feedback) in enumerate(scenarios):
    opts = ''.join(f'''<button type="button" class="choice" data-choice="{j}"><span class="letter" aria-hidden="true">{chr(65+j)}</span><span class="stack">{bi(a,b)}</span></button>'''
                   for j, (a, b) in enumerate(choices))
    answers = ''.join(f'''<div data-explanation="{j}" hidden>
    <strong>{row("Good call." if j == right else "Look again.", "判断得对。" if j == right else "再想一想。")}</strong>
    {prose(a + (" " + feedback[right][0] if j != right else ""), b + (feedback[right][1] if j != right else ""))}</div>'''
                      for j, (a, b) in enumerate(feedback))
    questions.append(f'''<section class="scenario" data-step="{i}" data-correct="{right}">
    <div class="scenario-title">{h("h2", en, zh)}<span class="quiz-position"><span class="visually-hidden">Scenario / 情境 </span>{i+1} / 3</span></div>
    {prose(q, cq)}<div class="choices" role="group" aria-label="Choose a response / 选择一个做法">{opts}</div>
    <div class="feedback" tabindex="-1" hidden>{answers}</div>
    <button class="primary quiz-next" type="button" hidden>{row("Next scenario" if i < 2 else "See takeaway","下一题" if i < 2 else "查看要点")}{icon("arrow")}</button>
    <noscript><ol type="A">{''.join(f"<li>{row(a,b)}</li>" for a,b in choices)}</ol>{prose(f"Answer: {chr(65+right)}. {feedback[right][0]}",f"答案：{chr(65+right)}。{feedback[right][1]}")}</noscript></section>''')
takeaway = prose("A recent forward is not a recent source. Open the original, check when it applies, and share the link. If two versions disagree, ask the school first.", "刚收到，不等于刚发布。打开原文，核对适用日期，再分享链接。如果两个版本不一致，先问学校。")
practice = f'''<section id="practice" data-page>{chapter_head(2)}
<div id="quiz">{''.join(questions)}
<div class="quiz-result" id="quiz-result" hidden tabindex="-1"><div class="result-mark">{icon("check")}</div>
{h("h2","One thing to take away","记住一个要点")}<p class="score" id="quiz-score"></p>{takeaway}
<button type="button" class="subtle-button" id="restart-quiz">{icon("reset")}{row("Try again","重新练习")}</button></div>
</div><noscript>{h("h2","Takeaway","要点")}{takeaway}</noscript>
{onward("action","What you can do","你可以做什么")}</section>'''

checks = [
    ("I opened the notice on the school’s own channel.", "我已在学校自己的渠道打开通知。"),
    ("The date, year and group match this event.", "我已确认日期、学年和适用人群。"),
    ("I looked for a correction and checked anything unclear.", "我已查找后续更正，并问清不明白的细节。"),
    ("My message includes the original link or where to find the notice.", "我的消息附有原文链接，或写明了在哪里能找到原文。"),
]
check_items = ''.join(f'<label class="check-item"><input type="checkbox" name="notice-check" value="{i}"><span class="box" aria-hidden="true">{icon("check")}</span><span class="stack">{bi(a,b)}</span></label>' for i,(a,b) in enumerate(checks))
action = f'''<section id="action" data-page>{chapter_head(3)}
{example("If you’re a student", "给同学的建议", "Ask “Where can I read the whole notice?” Look at the date with a trusted adult. You can pause instead of forwarding something you don’t understand.", "可以问一句：“在哪里能读到完整通知？”和信任的大人一起看日期。没看懂时，可以先不转发。","h2")}
{example("If you’re an adult", "给成年人的建议", "Show a child how you find the school’s notice. Read it together in a language they understand. If you shared an older plan, reply in the same chat with the correction and the source.", "让孩子看看你是怎样找到学校通知的，再用他们能理解的语言一起阅读。如果发过旧安排，就在原来的群聊里更正并附上来源。","h2")}
<section class="check-sheet" aria-labelledby="check-heading"><div class="check-title"><h2 id="check-heading">{bi("Before I forward","我的转发前清单")}</h2>{icon("tickbox")}</div>
{check_items}<div class="progress-row"><progress id="check-meter" value="0" max="4" aria-label="Checklist progress / 核实进度"></progress>
<output id="check-count" aria-live="polite">0 / 4</output></div>
<p id="check-done" class="completion" hidden>{row("Ready to share the source.","现在可以分享原文了。")}</p>
<button id="clear-checks" type="button" class="quiet-button">{icon("reset")}{row("Start a new check","开始新一轮核实")}</button>
</section>
{h("h2","A family action plan","一个家庭行动计划")}
<div id="plan-text">{prose("This Friday, before pickup, I’ll check the latest gate notice with an adult. We’ll compare the date and gate, then send the original link to the person meeting me. If the school changes the plan, we’ll update the same chat.", "本周五放学前，我会和一位大人一起查看最新的接送通知。我们会核对日期和校门，把原文链接发给来接我的人。如果学校调整安排，我们会在同一个群聊里更新消息。")}</div>
<button type="button" id="copy-plan" class="subtle-button">{icon("copy")}{row("Copy the plan","复制行动计划")}</button><span class="copy-status" id="copy-status" role="status"></span>
{onward("sources","View sources","查看来源")}</section>'''

sources_data = [
    ("Convention on the Rights of the Child, Article 17", "《儿童权利公约》第 17 条",
     "Treaty text for the rights explanation and the first fact-check question.", "用于权利解读和第一条事实问答的公约原文。",
     [("https://www.unicef.org.uk/wp-content/uploads/2010/05/UNCRC_united_nations_convention_on_the_rights_of_the_child.pdf", "English PDF · UNICEF UK", "en"), ("https://www.un.org/zh/documents/treaty/A-RES-44-25","中文原文 · 联合国","zh-Hans")]),
    ("SIFT (The Four Moves)", "SIFT 四步核查法",
     "Mike Caulfield’s explanation of tracing claims and media back to the original context informs our screenshot advice.", "迈克·考尔菲尔德关于追溯原始语境的说明，是本站截图核查建议的依据。",
     [("https://hapgood.us/2019/06/19/sift-the-four-moves/", "Hapgood · SIFT (The Four Moves)", "en")]),
    ("NYC Public Schools: Calendar", "纽约市公立学校：学校日历",
     "The winter recess entry supplies the original dates and wording in our comparison. The teaching crop and Chinese translation were made for this guide.", "寒假日历条目是对比示例中原始日期和英文措辞的来源。裁剪示例和中文翻译为本站教学制作。",
     [(calendar_entry,"Winter Recess, schools closed","en"),("https://www.schools.nyc.gov/calendar/2026-2027-school-year-calendar","2026–2027 School Year Calendar","en")]),
    ("Met Office: UK weather warnings", "英国气象局：英国天气预警",
     "A real date- and area-specific source for the comparison between a current warning and a saved map.", "具有明确日期和地区的真实来源，用于对比当前预警与已保存的地图。",
     [("https://weather.metoffice.gov.uk/warnings-and-advice/uk-warnings","Met Office · UK weather warnings","en")]),
]
source_rows = []
for i, (a,b,c,d,urls) in enumerate(sources_data,1):
    links = ' '.join(ext(*u) for u in urls)
    source_rows.append(f'<li id="ref-{i}" tabindex="-1"><span class="ref-id">[{i}]</span><div>{h("h2",a,b)}{prose(c,d)}<div class="source-links">{links}</div></div></li>')
asset_links = ' '.join(link(url,en,zh) for url,en,zh in [
    ("assets/campaign-poster.svg","Poster","海报"),("assets/check-route.svg","Infographic","信息图"),
    ("assets/station-mark.svg","Station mark","台标"),("#guide","Four chapter drawings","四幅章节插画"),("#film","Film & transcript","短片与台词")])
sources = f'''<section id="sources" data-page>{return_link()}{h("h1","Sources & credits","资料与创作来源")}
{prose("Follow a claim back to the people who published it. These are the sources used in the guide.", "沿着资料链接追溯到发布者。以下是这份指南实际使用的来源。")}
<ol class="reference-list">{''.join(source_rows)}</ol>
{h("h2","Original campaign materials","本站原创素材")}
{prose("The station mark, poster, four chapter illustrations, notice-check diagram, example messages and illustrated film were created for this site. Apart from the cited NYC calendar excerpt, school notices in the guide are fictional teaching examples.", "台标、海报、四幅章节插画、核实路线图、模拟消息和图解短片均为本站创作。除已注明出处的纽约市学校日历摘录外，指南中的校讯均为模拟教学示例。")}
<div class="asset-links">{asset_links}</div>
{h("h3","Type credits","字体来源")}
<p class="font-credits">{ext("https://github.com/google/fonts/tree/main/ofl/bricolagegrotesque","Bricolage Grotesque","en")} (<a href="assets/fonts/bricolage-OFL.txt">OFL</a>) ·
{ext("https://github.com/google/fonts/tree/main/ofl/publicsans","Public Sans","en")} (<a href="assets/fonts/public-sans-OFL.txt">OFL</a>).</p>
{onward("home","Campaign home","倡导首页")}</section>'''

poster = f'''<section id="poster" data-page>{return_link()}{h("h1","Check the source","核对来源")}
<figure class="poster-page"><img src="assets/campaign-poster.svg" alt="A dated school notice behind a megaphone, with a yellow checked seal. 一张有日期的校讯、一只喇叭和黄色核实印记。" width="660" height="452">
<figcaption><span class="fig-number">Fig. 01</span>{row("Original campaign poster","原创倡导海报")}</figcaption></figure>
{prose("The loudest message is not always the latest one. Look for the date on the notice before adding your voice.", "声音最大的消息不一定最新。转发前，先看看通知上的日期。")}
<a class="primary" href="assets/campaign-poster.svg" download="Signal-17-poster.svg">{icon("download")}{row("Save poster","下载海报")}</a>
{onward("why","Why it matters","为何重要")}</section>'''

script_lines = [
    ("A photo says “north gate.” Is that today’s plan?", "一张照片写着“北门”。这是今天的安排吗？"),
    ("I’ll open the school’s own pickup notice.", "我先打开学校发布的接送通知。"),
    ("The date matches. Today it says “east gate.”", "日期对得上。今天写的是“东门”。"),
    ("I’ll share the link, so my family can read it too.", "我把原文链接发给家人，让他们也能看到。"),
    ("Check before you share.", "转发前，先核实。"),
]
script_list = ''.join(f'<li><span class="script-time">0:{i*6:02}</span><span class="stack">{bi(a,b)}</span></li>' for i,(a,b) in enumerate(script_lines))
film = f'''<section id="film" data-page><a class="back-link" href="#home">{icon("back")}{row("Campaign home","倡导首页")}</a>
{h("h1","The campaign film","倡导短片")}
{prose("Follow one pickup message from a cropped photo to the original school notice. This 30-second illustrated example has on-screen English and Chinese captions and no audio.", "跟随一条接送消息，从裁剪后的照片找到学校原文。这段 30 秒的图解示范片内含中英字幕，无声播放。")}
<video id="campaign-video" class="video" controls playsinline preload="none" poster="assets/film-cover.jpg" width="960" height="540" aria-label="Check before you share, illustrated campaign film / 转发前先核实，图解示范短片">
<source src="assets/campaign-film.mp4" type="video/mp4">
<a href="assets/campaign-film.mp4">{row("Download the film","下载影片")}</a></video>
<div class="video-caption"><span>{icon("clock")} 0:30</span><a href="assets/campaign-film.mp4" target="_blank" rel="noopener">{icon("external")}{row("Open video file","打开视频文件")}</a></div>
<details class="answer transcript"><summary>{row("Read the transcript","阅读双语台词")}{icon("down")}</summary><ol class="script-lines">{script_list}</ol></details>
<div id="class-cut" hidden><h2>{row("Our class recording","班级实拍")}</h2><video class="video" controls playsinline preload="none" aria-label="Class campaign video / 班级宣传视频"></video></div>
{h("h2","Give everyone a line","让每个人都说一句")}
{prose("Use the example as a rehearsal script. Give each class member a speaking turn; split the lines or add a checked school example for a larger class. The webmaster or video lead edits the class recording and the webmaster publishes it here.", "可以用示范台词排练。为每位同学安排一句话；人数较多时，可以拆分台词，或加入核实过的校园例子。网页管理员或视频负责人剪辑，由网页管理员在此发布班级成片。")}
<a class="subtle-button" href="assets/class-script.txt" download>{icon("download")}{row("Get the class script","下载班级脚本")}</a>
{onward("practice","Try a scenario","试做情境题")}</section>'''

index = f'''<!doctype html>
<html lang="en" data-language="both">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#faf9f4">
<meta name="description" content="Check school notices before sharing. A bilingual family guide to Article 17. 从《儿童权利公约》第17条出发，家校一起核实消息。">
<title>Signal 17 校园信号站 — Check before you share</title>
<link rel="icon" type="image/svg+xml" href="assets/station-mark.svg">
<link rel="stylesheet" href="styles.css">
<script>document.documentElement.classList.add('js');try{{const v=localStorage.getItem('signal17:language');if(['en','zh','both'].includes(v))document.documentElement.dataset.language=v}}catch{{}}</script>
<script src="class-film.js" defer></script><script src="app.js" defer></script>
</head><body>
<a class="skip-link" href="#main-content">{row("Skip to content","跳到正文")}</a>
{sprite}
<header class="masthead"><div class="wrap mast-inner">{brand}<nav class="main-nav" aria-label="Main navigation / 主导航">{nav}</nav>
<div class="language"><button id="language-toggle" class="language-toggle" type="button" aria-expanded="false" aria-controls="language-choices" aria-label="Reading language / 阅读语言">{icon("globe")}<span id="language-current">EN / 中文</span>{icon("down")}</button>
<div id="language-choices" class="language-choices" role="group" aria-label="Reading language / 阅读语言" hidden>
{''.join(f'<button type="button" data-language-option="{value}" aria-pressed="false">{label}{icon("check")}</button>' for value,label in [('both','English + 中文'),('zh','简体中文'),('en','English')])}</div></div>
</div></header>
<main id="main-content" tabindex="-1">{home}
<div class="wrap reader" id="reader">
<aside class="contents"><nav aria-label="Guide chapters / 指南章节">
<a class="contents-heading" href="#guide">{icon("book")}{row("Field guide","行动指南")}</a>
{side_links}<a class="side-film" href="#film" data-side="film">{icon("play")}{row("Campaign film","倡导短片")}</a></nav></aside>
<div class="reading-column">{why}{facts}{practice}{action}{sources}{poster}{film}</div>
</div></main>
<footer class="footer"><div class="wrap"><div class="footer-id">{icon("sound")}<strong>Signal 17</strong><span class="zh" lang="zh-Hans">校园信号站</span></div>
<span>{row("An Article 17 campaign","《儿童权利公约》第17条倡导活动")}</span>
<a href="#sources">{row("Sources","资料来源")}{icon("external")}</a></div></footer>
</body></html>'''
(ROOT / "assets/class-script.txt").write_text(
    "Signal 17 校园信号站\nClass campaign video / 班级宣传视频\n\n"
    "Every student speaks. Assign each person a line or part of one; add paired examples for larger groups.\n"
    "人人发言：每人负责一句或半句；人数较多时，增加成对的核实例子。\n"
    "Film only material you have permission to publish. Record one take per speaker; the webmaster or video lead edits, the webmaster publishes.\n"
    "只拍摄获准发布的素材。每位同学录制一段，由网页管理员或视频负责人剪辑，再由网页管理员发布。\n\n" +
    "\n\n".join(f"{i+1}. ______________\n{a}\n{b}" for i,(a,b) in enumerate(script_lines)) + "\n", encoding="utf-8")

# file:// documents have opaque origins in some browsers. Small, downloadable
# originals get a data-URL fallback so Save still downloads rather than navigating.
save_data = {}
for path, mime in [("assets/campaign-poster.svg","image/svg+xml"),("assets/check-route.svg","image/svg+xml"),("assets/class-script.txt","text/plain;charset=utf-8")]:
    save_data[path] = f"data:{mime};base64," + b64encode((ROOT / path).read_bytes()).decode("ascii")
index = index.replace("</body>", '<script type="application/json" id="local-originals">' + json.dumps(save_data, separators=(",",":")) + "</script>\n</body>")
(ROOT / "index.html").write_text(index, encoding="utf-8")
