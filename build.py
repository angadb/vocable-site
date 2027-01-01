#!/usr/bin/env python3
"""Builds the Gud apps site: plain static HTML, written next to this file.

Run `python3 build.py` after changing anything here or in `content/`, then
commit the generated pages too (GitHub Pages serves them as they are).
All links are relative, so the site works under any base path.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).parent
# Only used for social-sharing tags, which need absolute URLs.
BASE = "https://angadb.github.io/vocable-site/"
MAKER = "Angad Bedi"
LEGAL_NAME = "Angad Singh Bedi"
YEAR = "2026"

APPS = {
    "vocable": {
        "name": "Talkgud",
        "kicker": "A word a day",
        "line": "One good word each morning, and it comes back before you forget it.",
        "lede": "One word a day with its meaning and an example. Earlier words come back when you are due to forget them. Every feature is free.",
        "status": "On the App Store",
        "live": True,
        "store_id": "6761419750",
        "email": "GudApps@icloud.com",
        "lead": ("Today's word", "serendipity", "The occurrence of events by chance in a happy or beneficial way."),
        "features": [
            ("A word every morning", "Its meaning, an example, and a button to hear it said. No repeats until you have seen them all."),
            ("Still with you?", "An earlier word comes back with only its meaning. Know it and the gap grows: 2 days, then 7, then 30."),
            ("Ten seconds is enough", "Opening the app counts. The streak has a weekly freeze, because life happens."),
            ("A quiz when you want one", "Five words, no typing, no setup. Words you miss come back sooner."),
            ("Works offline", "Every word the app ships with has its meaning built in."),
            ("Reminders you choose", "The word in the morning, at the time you pick. Everything else stays quiet unless you turn it on."),
        ],
        "data": "No account, no ads, no tracking. Your words stay on your phone and in your own iCloud, where sync is on unless you turn it off in Settings. Meanings for the app's own words are built in. Looking up any other word asks the Free Dictionary API, which is sent that word and nothing else. Tips are handled by Apple's App Store.",
        "extra": ("Free, with a tip jar", "There is no subscription and nothing to unlock. An optional tip inside the app helps cover the developer account fee."),
        "has_terms": True,
    },
    "cyclesync": {
        "name": "Lovegud",
        "kicker": "A daily cue for partners",
        "line": "One quiet cue a day for the partner of someone with a cycle.",
        "lede": "A discreet helper for partners. It tells you what to offer today, shows roughly where the month is going, and keeps a short playbook written from evidence.",
        "status": "On the App Store",
        "live": True,
        "store_id": "6820397715",
        "email": "GudApps@icloud.com",
        "lead": ("Today", "Comfort", "A warm drink and an early night are on offer. No questions asked."),
        "features": [
            ("One cue a day", "A single suggestion for what to offer today. It never tells you how anyone feels."),
            ("A calendar that admits doubt", "The next start is shown as a window, estimated from the dates you have logged."),
            ("A playbook from evidence", "Short, practical and sourced. It includes what you need too."),
            ("Phases you can move", "Change how long Comfort, Romance and Steady last. Patience stays counted back from the next start."),
            ("Discreet by design", "Lock it with Face ID. Widgets, notifications and Siri never show dates or counts."),
            ("Without opening it", "Widgets, a Lock Screen control and Shortcuts show the day's cue or log a new start."),
        ],
        "data": "No account, no analytics and no server of mine. The dates and settings you enter stay on your phone. The app asks Apple's App Store about optional tips, and nothing you enter goes with that. A backup is a file you export yourself and keep wherever you like.",
        "extra": None,
        "has_terms": False,
    },
    "rungud": {
        "name": "Rungud",
        "kicker": "Running, from Apple Health",
        "line": "A training plan built on the phone from the runs you already do.",
        "lede": "Rungud reads your runs from Apple Health, builds a plan from plain rules, and adjusts the weeks ahead to what you actually ran. No coach in the cloud.",
        "status": "On the App Store",
        "live": True,
        "store_id": "6826770212",
        "email": "GudApps@icloud.com",
        "lead": ("Today's run", "8 km easy", "Conversational pace. If you can't chat, you're racing."),
        "features": [
            ("Reads, never writes", "Your running and walking workouts, with their distance and heart rate, and your VO2 max come from Apple Health. Rungud only reads them."),
            ("A plan from rules", "Phases, weekly distance and paces worked out on the phone. No AI and no server."),
            ("It adjusts to you", "Missed a run or ran long? The weeks ahead change to fit."),
            ("Your data, out", "Export your runs as CSV or JSON, or as a summary you can hand to whoever coaches you."),
        ],
        "data": "No account and no server of mine. The app asks Apple's App Store about the optional Coaching purchase. Health data is read on your phone and stays there. Nothing is used for advertising, and nothing is shared unless you export a file yourself.",
        "extra": None,
        "has_terms": False,
    },
    "met": {
        "name": "Minglegud",
        "kicker": "Remember the people you meet",
        "line": "Say who you met. Minglegud keeps the name, the face and how you know them.",
        "lede": "Tell it who you met, the way you'd tell a friend. Minglegud sorts that into a card, gives it a face you'll recognise, and quizzes you before the name slips.",
        "status": "Coming soon",
        "live": False,
        "email": "GudApps@icloud.com",
        "lead": ("Due today", "4 people", "Start with Sneh, then 3 more."),
        "features": [
            ("Say it, don't file it", "Speak or type a few lines. Apple Intelligence sorts them into a card on your iPhone."),
            ("A face you'll recognise", "Describe someone and your iPhone draws them. Or use their initials."),
            ("How you know them", "Every person has a trail: through Alex, through work. Circles hold the rest."),
            ("Review before it fades", "Short spaced reviews for names, faces and the facts worth keeping."),
        ],
        "data": "No account, no analytics and no network requests of its own. What you note about people stays on your iPhone. The microphone is used only when you tap it, and what you say is transcribed on the phone and not kept.",
        "extra": None,
        "has_terms": False,
    },
    "gymgud": {
        "name": "Gymgud",
        "kicker": "An easy lift log",
        "line": "An easy lift log that works like a music player.",
        "lede": "Tap a lift to start it. Set the weight and reps, tap Did it, and skip to the next. Set lists work like playlists, and the Lock Screen has the controls. Logging is free. Optional Coaching adds targets and ideas for one payment.",
        "status": "Coming soon",
        "live": False,
        "email": "GudApps@icloud.com",
        "lead": ("Up first", "Bench press", "Last time 20 kg x 8."),
        "features": [
            ("Now Playing for your workout", "The lift on screen, its chart, last time, and big buttons for weight and reps. Rest counts itself."),
            ("Set lists, like playlists", "Start one, skip ahead, or line up what comes next. Or just search for a lift and go."),
            ("Shows what is moving", "Each lift is marked when it has stopped moving, with a chart of its last sessions."),
            ("If you also run", "Your week can show your runs beside your gym days, and keep heavy legs away from a hard run. Leave it off if you don't run."),
            ("Saves to Apple Health", "Each finished session is saved as a strength workout, with start and end time only."),
            ("Your data, out", "A spreadsheet with a row per set, or a backup file with photos. Both go only where you send them."),
        ],
        "data": "No account, no analytics and no server of mine. Your lift log stays on your phone, with a restore copy in your own iCloud that leaves out body weight. The optional Coaching purchase goes through Apple. It reads running workouts and body weight from Apple Health, and saves each session to it. If Rungud is installed, the two share your week through a folder on the phone.",
        "extra": None,
        "has_terms": False,
    },
    "bolgud": {
        "name": "Bolgud",
        "kicker": "Learn to read Punjabi",
        "line": "Learn to read Gurmukhi, then the words, a few cards a day.",
        "lede": "Bolgud teaches adults to read Gurmukhi, then core Punjabi words and phrases, a few cards a day. Letters come first. The words can wait.",
        "status": "Coming soon",
        "live": False,
        "email": "GudApps@icloud.com",
        "lead": ("Today's lesson", "5 new", "Letters first. The words can wait."),
        "features": [
            ("Read the script", "57 letter cards in lesson order, each with how it sounds and an example word."),
            ("Words unlock with letters", "A word appears only once you have met every letter in it."),
            ("Cards come back on schedule", "Say Again, Hard, Good or Easy and the card returns when you are due to forget it."),
            ("Then a spoken track", "300 core words, plus phrases, verbs and folk sayings."),
            ("A letter a day on your Home Screen", "An optional widget, and an optional daily reminder that never says what you are learning."),
        ],
        "data": "No account, no ads, no tracking and no network. Your progress stays on your phone. It does not use the microphone, camera or Health.",
        "extra": None,
        "has_terms": False,
    },
    "eatgud": {
        "name": "Eatgud",
        "kicker": "Log what you eat from a photo",
        "line": "Take a photo of your plate. Eatgud does the sums.",
        "lede": "Eatgud names the foods in a photo of your meal, on your iPhone, and works out calories and macros from a table inside the app. You check each portion before anything is logged. It is not a diet app.",
        "status": "Coming soon",
        "live": False,
        "email": "GudApps@icloud.com",
        "lead": ("Today", "1,240 calories", "3 meals, 2 estimates."),
        "features": [
            ("Photo to plate", "Apple's on-device model names the foods. Without Apple Intelligence, add them by hand."),
            ("You stay in charge", "Swap a food, change a portion, or add one. Nothing is logged until you say so."),
            ("Numbers from a table", "Approximate values for 175 common foods, stored in the app. Not from the photo and not from the internet."),
            ("It learns your portions", "Correct a large bowl of rice once and the next one starts where you left it."),
            ("Today, Meals, Trends", "Totals, a week at a glance, and 7 and 30 day averages. Daily targets are optional and nothing is graded."),
        ],
        "data": "No account, no ads, no tracking and no network. Your meals and photos stay on your phone, and the photo is read on the phone. It does not use Apple Health.",
        "extra": None,
        "has_terms": False,
    },
}
ORDER = ["vocable", "cyclesync", "rungud", "met", "gymgud", "bolgud", "eatgud"]
# The apps the site shows: on sale or with Apple. The others keep their pages
# (older versions of the live apps link to them) but nothing here lists them.
LISTED = ["vocable", "cyclesync", "rungud", "gymgud"]


# The icon objects off their tiles, on the 120 grid of make-icons.swift.
# Colors come from site.css: --obj, --obj2 and --ground (whatever is behind).
# Each viewBox is cut tight so the object can stand on an edge.
def _dot(x, y, r=8):
    return f'<circle class="pea" cx="{x}" cy="{y}" r="{r}"/>'


OBJECTS = {
    "vocable": ("26 19 68 71",
        '<path fill="var(--obj)" d="M60 46C50 39 37 38 26 42V86C37 82 50 83 60 90Z"/>'
        '<path fill="var(--obj2)" d="M60 46C70 39 83 38 94 42V86C83 82 70 83 60 90Z"/>' + _dot(60, 27)),
    "cyclesync": ("22 30 70 68",
        '<path fill="var(--obj)" d="M50.6 30.43A34 34 0 1 0 88.55 73.81A29 29 0 0 1 50.6 30.43Z"/>' + _dot(84, 40)),
    "rungud": ("20 33 80 57",
        '<rect fill="var(--obj)" x="20" y="36" width="80" height="54" rx="27"/>'
        '<rect fill="var(--obj2)" x="31" y="47" width="58" height="32" rx="16"/>'
        '<rect fill="var(--ground)" x="42" y="58" width="36" height="10" rx="5"/>' + _dot(80, 41)),
    "met": ("24 26 72 72",
        '<circle fill="var(--obj)" cx="60" cy="62" r="36"/>'
        '<path fill="none" stroke="var(--ground)" stroke-width="5" stroke-linecap="round" d="M40 57Q47 51 54 57M43 73Q60 88 77 73"/>' + _dot(74, 55)),
    "gymgud": ("14 28 94 64",
        '<g fill="var(--obj)"><rect x="22" y="55" width="69" height="10" rx="5"/><rect x="14" y="40" width="9" height="40" rx="3"/>'
        '<rect x="25" y="28" width="12" height="64" rx="4"/><rect x="74" y="28" width="12" height="64" rx="4"/>'
        '<rect x="88" y="40" width="9" height="40" rx="3"/></g>' + _dot(100, 60)),
    "bolgud": ("25.5 26.4 69 63.2",
        '<path fill="var(--obj)" stroke="var(--obj)" stroke-width="3.2" stroke-linejoin="round" d="M54.1 88.0C64.0 88.0 69.9 82.1 70.0 75.3C70.0 70.2 65.9 66.3 60.7 65.9L61.0 67.1C67.7 66.4 72.0 60.7 72.0 52.7L72.0 46.9L63.2 46.9L63.2 52.2C63.2 58.0 60.7 61.2 55.2 61.2L42.4 61.2L42.4 59.4C42.4 53.5 42.7 46.7 44.6 42.1C46.2 38.1 49.3 35.4 54.0 35.4C59.5 35.4 63.2 38.9 63.2 45.4L72.1 45.4C72.1 35.9 65.5 28.0 54.2 28.0C45.2 28.0 39.3 33.0 36.3 39.7C33.9 45.0 33.6 51.9 33.6 58.4C33.6 65.7 34.0 72.1 36.4 77.2C39.2 83.5 44.7 88.0 54.1 88.0ZM42.8 67.9L53.3 67.9C59.1 67.9 61.3 70.7 61.3 74.1C61.2 78.1 58.5 80.7 53.7 80.7C49.2 80.7 46.0 78.1 44.4 74.5C43.4 72.6 43.1 70.5 42.8 67.9ZM27.5 50.5L77.5 50.5L77.5 43.6L27.5 43.6Z"/>' + _dot(85.2, 79, 9)),
    "eatgud": ("20 22 80 80",
        '<circle fill="var(--obj)" cx="60" cy="62" r="40"/><circle fill="var(--obj2)" cx="60" cy="62" r="27"/>' + _dot(66, 57, 9)),
}

# Real captures from each app's marketing/app-store folder, cut above the tab
# bar. The first is the hero; the rest get a caption further down the page.
SCREENS = {
    "vocable": [("today", "Talkgud's Today screen: the word resilient, its meaning and a button to hear it"),
                ("word", "A word card for resilient, with its meaning and an example", "Every word gets a card of its own."),
                ("widgets", "Talkgud's widgets page, with a Lock Screen preview", "Or read it on the Lock Screen and skip the app.")],
    "cyclesync": [("today", "Lovegud's Today screen: the cue Adventures and one thing to offer"),
                  ("widgets", "Lovegud's widgets page, with a Lock Screen preview", "One word and a bar on the Lock Screen. Nothing a stranger could read.")],
    "rungud": [("today", "Rungud's Today screen: a 5 km time trial and this week's distance"),
               ("plan", "Rungud's Plan screen: week 3 of 10 and the shape of the plan", "The whole plan, and where you are in it."),
               ("history", "Rungud's History screen: three months of distance and recent runs", "Every run Apple Health knows about.")],
}


def drawing(key):
    box, shapes = OBJECTS[key]
    _, _, w, h = box.split()
    return f'<svg class="object" viewBox="{box}" width="{w}" height="{h}" aria-hidden="true">{shapes}</svg>'


def screen(key, name, alt, up="", lazy=True):
    return (f'<img class="screen" src="{up}assets/screens/{key}-{name}.jpg" alt="{escape(alt)}" '
            f'width="598" height="1060"{" loading=\"lazy\"" if lazy else ""}>')


def dotted(text):
    """A hero word or line ending in the brand dot as its full stop."""
    return f'{escape(text)}<span class="dot" aria-hidden="true">.</span>'


def page(path, title, description, top, body, app=None, nav=()):
    depth = len(Path(path).parts) - 1
    up = "../" * depth
    icon = f"{up}assets/icons/{app}.png" if app else f"{up}assets/dot.svg"
    social = BASE + (f"assets/icons/{app}.png" if app else "assets/icons/vocable.png")
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if current else ""}>{escape(label)}</a>'
        for label, href, current in nav
    )
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="color-scheme" content="light dark">{store_banner(app)}
<link rel="icon" href="{icon}">
<link rel="apple-touch-icon" href="{icon}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}{'' if path == 'index.html' else path.replace('index.html', '')}">
<meta property="og:image" content="{social}">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body{f' data-app="{app}"' if app else ''}>
<header class="top">
<nav class="nav wrap" aria-label="Site">
<a class="mark" href="{up}index.html">Gud apps<span class="dot" aria-hidden="true">.</span></a>
{f'<div class="links">{links}</div>' if links else ''}
</nav>
{top}
</header>
{body}
<footer>
<div class="wrap">
<div>
<div class="maker">{MAKER}<span class="dot" aria-hidden="true">.</span></div>
<div class="family">Gud apps. &copy; {YEAR} {LEGAL_NAME}</div>
</div>
<div class="links">{footer_links(app, up)}</div>
</div>
</footer>
</body>
</html>
"""
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html)


def store_banner(app):
    """Safari's own banner offering the app, on pages for an app that is on sale."""
    store_id = APPS.get(app, {}).get("store_id") if app else None
    return f'\n<meta name="apple-itunes-app" content="app-id={store_id}">' if store_id else ""


def get_it(info):
    """The App Store button, or a plain line for an app that is not out yet."""
    if info.get("store_id"):
        return f'<a class="button" href="https://apps.apple.com/app/id{info["store_id"]}">Get it on the App Store</a>'
    return f'<span class="soon">{escape(info["status"])}</span>'


def footer_links(app, up):
    if not app:
        return "".join(f'<a href="{key}/index.html">{APPS[key]["name"]}</a>' for key in LISTED)
    info = APPS[app]
    links = [("Privacy", "privacy.html")]
    if info["has_terms"]:
        links.append(("Terms", "terms.html"))
    links.append(("Support", "support.html"))
    links.append(("All apps", f"{up}index.html"))
    return "".join(f'<a href="{href}">{label}</a>' for label, href in links)


def app_nav(app, current):
    info = APPS[app]
    items = [(info["name"], "index.html"), ("Privacy", "privacy.html")]
    if info["has_terms"]:
        items.append(("Terms", "terms.html"))
    items.append(("Support", "support.html"))
    return [(label, href, href == current) for label, href in items]


def shelf(keys, up="", short=False):
    """The objects in a row, standing on whatever comes next on the page."""
    items = ""
    for key in keys:
        line = f'<span class="short">{escape(SHORT[key])}</span>' if short else ""
        items += (f'<li data-app="{key}"><a href="{up}{key}/index.html"><span class="label"><span class="name">{escape(APPS[key]["name"])}</span>'
                  f'{line}</span>{drawing(key)}</a></li>\n')
    return f'<ul class="shelf{" with-lines" if short else ""}">\n{items}</ul>'


def home():
    bands = soon = ""
    for key in LISTED:
        info = APPS[key]
        if key in SCREENS:
            name, alt = SCREENS[key][0][:2]
            bands += f"""<section class="band" data-app="{key}">
<div class="wrap">
<div class="words">
<h2 class="display">{dotted(info["name"])}</h2>
<p class="line">{escape(info["line"])}</p>
<p class="actions">{get_it(info)}<a href="{key}/index.html">More about {info["name"]}</a></p>
</div>
{screen(key, name, alt)}
</div>
</section>
"""
        else:
            soon += f"""<a class="block" data-app="{key}" href="{key}/index.html">
{drawing(key)}
<span class="words">
<strong class="display">{dotted(info["name"])}</strong>
<span class="line">{escape(info["line"])}</span>
</span>
</a>
"""
    top = f"""<div class="opening wrap">
<h1 class="display">Apps that mind their own business<span class="dot" aria-hidden="true">.</span></h1>
<p class="lede">Small apps for iPhone. Each one does a single job, keeps what you tell it on your phone, and then gets out of the way.</p>
</div>
<div class="wrap">
{shelf(LISTED)}
</div>"""
    body = f"""<main>
{bands}<section class="wrap coming">
<h2 class="display">Coming soon</h2>
<p>One more, on its way.</p>
</section>
<div class="quilt">
{soon}</div>
<section class="wrap split">
<h2 class="display">House rules</h2>
<dl class="facts">
<div><dt>Your data stays yours</dt><dd>No accounts and no servers of mine. What you put in an app stays on your phone, or in your own iCloud where an app offers sync; the only exceptions are a Talkgud word you look up, which is sent to the Free Dictionary API, and the web search Talkgud opens when you tap Search Web.</dd></div>
<div><dt>No ads, no tracking</dt><dd>None of the apps contain analytics, advertising or anything that follows you around.</dd></div>
<div><dt>One look, done properly</dt><dd>The apps follow your iPhone's text size, appearance and accessibility settings instead of inventing their own.</dd></div>
<div><dt>Made by one person</dt><dd>{MAKER} designs and builds all of them. No team, no investors, nobody to sell you to.</dd></div>
</dl>
</section>
</main>"""
    page("index.html", "Gud apps", "Small iPhone apps by Angad Bedi: Talkgud, Lovegud, Rungud and Gymgud. No accounts, no ads, no tracking.",
         top, body)


SHORT = {
    "vocable": "A word a day, and it comes back.",
    "cyclesync": "A daily cue for partners.",
    "rungud": "A running plan from the runs you already do.",
    "met": "Remember the people you meet.",
    "gymgud": "A lift log that works like a music player.",
    "bolgud": "Learn to read Punjabi.",
    "eatgud": "Log what you eat from a photo.",
}


def also_from(key):
    """Quiet list of the other Gud apps on an app page. Gymgud and Rungud lead with each other."""
    keys = [k for k in LISTED if k != key]
    pair = {"gymgud": "rungud", "rungud": "gymgud"}.get(key)
    if pair:
        keys.remove(pair)
        keys.insert(0, pair)
    return f"""<section class="also">
<div class="wrap">
<h2 class="display">Also from Gud apps</h2>
<p>Made by the same person, with the same rules: no accounts, no ads, no tracking.</p>
{shelf(keys, "../", short=True)}
</div>
</section>"""


def app_home(key):
    info = APPS[key]
    features = "".join(f'<div><dt>{escape(t)}</dt><dd>{escape(p)}</dd></div>\n' for t, p in info["features"])
    shots = SCREENS.get(key)
    if shots:
        figure = screen(key, *shots[0], up="../", lazy=False)
        sample = '<section class="shots">\n<div class="wrap">\n' + "".join(
            f'<figure><figcaption class="display">{escape(caption)}</figcaption>{screen(key, name, alt, up="../")}</figure>\n'
            for name, alt, caption in shots[1:]) + "</div>\n</section>"
    else:
        kicker, big, small = info["lead"]
        figure = drawing(key)
        sample = f"""<section class="sample">
<div class="wrap">
<p>{escape(kicker)}, for example</p>
<p class="big display">{dotted(big)}</p>
<p>{escape(small)}</p>
</div>
</section>"""
    extra = ""
    if info["extra"]:
        extra = f'<section class="wrap split"><h2 class="display">{escape(info["extra"][0])}</h2><p>{escape(info["extra"][1])}</p></section>'
    top = f"""<div class="opening wrap {"has-screen" if shots else "has-object"}">
<div class="words">
<h1 class="display">{dotted(info["name"])}</h1>
<p class="kind">{escape(info["kicker"])}</p>
<p class="lede">{escape(info["lede"])}</p>
<p class="actions">{get_it(info)}</p>
</div>
{figure}
</div>"""
    body = f"""<main>
<section class="wrap split">
<h2 class="display">What it does</h2>
<dl class="facts">
{features}</dl>
</section>
{sample}
{extra}
<section class="wrap split">
<h2 class="display">Your data</h2>
<p>{escape(info["data"])} The full version is in the <a href="privacy.html">privacy policy</a>.</p>
</section>
{also_from(key)}
</main>"""
    page(f"{key}/index.html", f'{info["name"]}: {info["kicker"]}', info["lede"], top, body, app=key, nav=app_nav(key, "index.html"))


def doc(key, file, heading, date_line, inner, description):
    info = APPS[key]
    top = f"""<div class="wrap title">
<h1 class="display">{escape(heading)}</h1>
<p class="date">{escape(date_line)}</p>
</div>"""
    body = f"""<main class="wrap doc">
{inner}
</main>"""
    page(f"{key}/{file}", f'{info["name"]}: {heading}', description, top, body, app=key, nav=app_nav(key, file))


def fragment(name):
    """A hand-written HTML fragment from content/. First line is a comment holding the date line."""
    text = (ROOT / "content" / name).read_text()
    first, rest = text.split("\n", 1)
    return first.replace("<!--", "").replace("-->", "").strip(), rest


def support(key):
    info = APPS[key]
    inner, _ = None, None
    date, inner = fragment(f"{key}-support.html")
    mail = info["email"]
    inner = inner.replace("{{EMAIL}}", f'<a href="mailto:{mail}">{mail}</a>')
    doc(key, "support.html", "Support", date, inner, f'Help and contact for {info["name"]}.')


def redirect(path, target, label):
    (ROOT / path).write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{label}</title>
<link rel="canonical" href="{target}">
<meta http-equiv="refresh" content="0; url={target}">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<main class="wrap doc">
<p>This page has moved: <a href="{target}">{label}</a>.</p>
</main>
</body>
</html>
""")


def main():
    home()
    for key in ORDER:
        info = APPS[key]
        app_home(key)
        date, inner = fragment(f"{key}-privacy.html")
        mail = info["email"]
        inner = inner.replace("{{EMAIL}}", f'<a href="mailto:{mail}">{mail}</a>')
        doc(key, "privacy.html", "Privacy Policy", date, inner, f'What {info["name"]} does with your data' + (": it stays on your device." if key == "vocable" else "."))
        if info["has_terms"]:
            date, inner = fragment(f"{key}-terms.html")
            doc(key, "terms.html", "Terms & Conditions", date, inner, f'Terms for using {info["name"]}.')
        support(key)
    # The shipped Talkgud listing links to these two addresses. Keep them working.
    redirect("privacy.html", "vocable/privacy.html", "Talkgud privacy policy")
    redirect("terms.html", "vocable/terms.html", "Talkgud terms")
    print("built", sum(1 for _ in ROOT.rglob("*.html")), "pages")


if __name__ == "__main__":
    main()
