#!/usr/bin/env python3
"""Build the /qa/ section for reininghorses.ai: hub, category pages, one page per question,
the sitemap entries and tools/qa_records.json (the export Horse Genius imports).

Run from anywhere:  python3 scripts/build_qa.py
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qa_core
import qa_part1, qa_part2, qa_part3, qa_part4  # noqa: F401  (importing registers the questions)
from qa_core import QA, CATS, SRC

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://reininghorses.ai'
CHECKED = 'December 10, 2026'
TODAY = '2026-12-10'
SUFFIX = ' | ReiningHorses.ai'
VIDEOS_FILE = ROOT / 'data/qa_videos.json'
VIDEOS = json.loads(VIDEOS_FILE.read_text(encoding='utf-8')) if VIDEOS_FILE.exists() else {}
CSS_VERSION = '1'

esc = lambda s: html.escape(s, quote=True)


def plain(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()


def check_meta(title, desc, where):
    assert len(title) + len(SUFFIX) <= 60, (where, 'title', len(title) + len(SUFFIX), title)
    assert 120 <= len(desc) <= 160, (where, 'description', len(desc), desc)


EXTRA_CSS = """
/* Q&A pages */
a.tab-btn{text-decoration:none;display:inline-block}
.qa-wrap{max-width:860px;margin:0 auto;padding:16px max(12px,env(safe-area-inset-right)) max(40px,env(safe-area-inset-bottom)) max(12px,env(safe-area-inset-left))}
.qa-crumb{font-size:.82rem;color:var(--ink-muted);margin-bottom:12px}
.qa-crumb a{color:var(--leather);text-decoration:none;font-weight:600}
.qa-card{background:var(--white);border:1px solid var(--border);border-radius:var(--radius-lg);padding:20px 18px;margin-bottom:16px}
.qa-card h1{font-family:'Playfair Display',serif;font-size:1.5rem;line-height:1.2;color:var(--leather-deeper);margin-bottom:14px}
.qa-short{background:var(--rope-pale);border-left:4px solid var(--rope);border-radius:6px;padding:12px 14px;font-size:1.02rem;font-weight:600;color:var(--ink);margin-bottom:14px}
.qa-card p{font-size:.96rem;line-height:1.7;color:var(--ink-soft);margin-bottom:12px}
.qa-card h2{font-family:'Playfair Display',serif;font-size:1.05rem;color:var(--leather-deeper);margin:18px 0 8px}
.qa-card ul{padding-left:20px}
.qa-card li{font-size:.92rem;line-height:1.6;margin-bottom:6px;color:var(--ink-soft)}
.qa-card a{color:var(--leather-dark)}
.qa-note{font-size:.78rem;color:var(--ink-muted);margin-top:12px}
.qa-related a{display:block;padding:9px 0;min-height:var(--tap);border-bottom:1px solid var(--border);text-decoration:none;font-weight:600;color:var(--ink)}
.qa-related h2 a{display:inline;padding:0;border:0;min-height:0}
.qa-card ol{padding-left:22px;margin-bottom:12px}
.qa-hub-section{margin-bottom:18px}
.qa-hub-section h2{font-family:'Playfair Display',serif;font-size:1.1rem;margin:0 0 4px}
.qa-hub-section h2 a{color:var(--leather-deeper);text-decoration:none}
.qa-hub-section h2 span{font-family:'Source Sans 3',sans-serif;font-size:.72rem;font-weight:700;background:var(--rope-pale);color:var(--leather);padding:2px 9px;border-radius:10px;margin-left:6px;vertical-align:middle}
.qa-hub-desc{font-size:.84rem;color:var(--ink-muted);margin-bottom:6px}
.qa-search{width:100%;padding:12px 16px;border:1.5px solid var(--border-strong);border-radius:var(--radius);font:inherit;font-size:1rem;margin-bottom:6px;background:var(--white)}
.qa-videos{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px}
.qa-video{position:relative;display:block;width:100%;aspect-ratio:4/3;border:0;padding:0;border-radius:8px;overflow:hidden;cursor:pointer;background:#000}
.qa-video img{width:100%;height:100%;object-fit:cover;display:block}
.qa-play{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#fff;font-size:2.4rem;background:rgba(0,0,0,.28)}
.qa-video-title{font-size:.82rem;line-height:1.35;margin:6px 0 0;color:var(--ink)}
.qa-video-title span{color:var(--ink-muted)}
.qa-video-card iframe{width:100%;aspect-ratio:4/3;border:0;border-radius:8px}
"""

NAV = [('/', 'Home'), ('/calendar.html', 'Event Calendar'), ('/trainers.html', 'Trainer Directory'),
       ('/results.html', 'Show Results'), ('/rules.html', 'Rules Guide'), ('/qa/', 'Q&A'),
       ('/hall-of-fame.html', 'Hall of Fame')]

HEAD_TOP = """<!DOCTYPE html>
<html lang="en">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-F3ZZR95E5Y"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-F3ZZR95E5Y');
</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#4A2D18">
"""

FOOTER = """<div class="revive-footer-zone">
  <ins data-revive-zoneid="31890" data-revive-id="727bec5e09208690b050ccfc6a45d384"></ins>
  <script async src="//servedby.revive-adserver.net/asyncjs.php"></script>
</div>
<footer>
  <div class="footer-logo">Reining<span>Horses</span>.ai</div>
  <p style="margin-bottom:8px">A Bridle &amp; Bit Magazine public service &mdash; Arizona's premier equestrian publication since 1978</p>
  <p><a href="/calendar.html">Calendar</a> &middot; <a href="/trainers.html">Trainers</a> &middot; <a href="/results.html">Results</a> &middot; <a href="/rules.html">Rules Guide</a> &middot; <a href="/qa/">Q&amp;A</a> &middot; <a href="/hall-of-fame.html">Hall of Fame</a> &middot; <a href="https://nrha.com" target="_blank" rel="noopener noreferrer">NRHA.com</a></p>
  <p style="margin-top:12px;font-size:0.74rem;opacity:0.5">&copy; 2026 ReiningHorses.AI &middot; A Bridle &amp; Bit Magazine Property</p>
  <p style="font-size:12px;font-weight:400;color:rgba(255,255,255,.55);letter-spacing:.04em;max-width:800px;margin:8px auto 0;line-height:1.6;">Legal Disclaimer: ReiningHorses.ai is an independent informational platform operated by Bridle &amp; Bit Magazine. Content covers reining events, trainers, results, and resources for educational purposes only. We do not sanction events or represent any organization, trainer, or competitor. Rules and facts are summarized from NRHA publications; the NRHA Handbook controls.</p>
</footer>
"""


def page(title, desc, path, body, schema=None, badge='Q&A', hero_title=None, hero_sub=None):
    check_meta(title, desc, path)
    url = f'{SITE}/{path}'
    nav = ''.join(f'<a class="tab-btn{" active" if lab == "Q&A" else ""}" href="{h}"{" aria-current=\"page\"" if lab == "Q&A" else ""}>{esc(lab)}</a>' for h, lab in NAV)
    nav += '<a class="tab-btn" href="https://nrha.com" target="_blank" rel="noopener">NRHA.com ↗</a>'
    ld = ''
    for s in (schema or []):
        ld += '<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False) + '</script>\n'
    full_title = title + SUFFIX
    out = (HEAD_TOP + f'<title>{esc(full_title)}</title>\n<meta name="description" content="{esc(desc)}">\n'
           f'<link rel="canonical" href="{url}">\n<meta property="og:title" content="{esc(full_title)}">\n'
           f'<meta property="og:description" content="{esc(desc)}">\n<meta property="og:url" content="{url}">\n<meta property="og:type" content="article">\n'
           '<meta name="robots" content="index, follow">\n'
           '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
           '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=Source+Sans+3:wght@400;500;600;700&display=swap" rel="stylesheet">\n'
           f'<link rel="stylesheet" href="/qa/qa.css?v={CSS_VERSION}">\n{ld}</head>\n<body>\n'
           '<a class="skip-link" href="#main-content">Skip to main content</a>\n'
           '<header class="topbar"><a class="topbar-logo" href="/">Reining<span>Horses</span>.ai</a><div class="topbar-divider"></div>'
           '<div class="topbar-tagline">Q&amp;A &mdash; a public service from <a href="https://www.bridleandbit.com" target="_blank" rel="noopener">Bridle &amp; Bit Magazine</a></div></header>\n'
           f'<nav class="tab-nav" aria-label="Site sections">{nav}</nav>\n'
           f'<div class="hero-banner"><div class="hero-badge">{esc(badge)}</div>'
           + (f'<p class="hero-title" style="margin-bottom:6px">{hero_title}</p>' if hero_title else '<p class="hero-title" style="margin-bottom:6px">Reining Horse <em>Q&amp;A</em></p>')
           + (f'<p class="hero-sub">{esc(hero_sub)}</p>' if hero_sub else '') + '</div>\n'
           f'<main id="main-content" class="qa-wrap">{body}</main>\n{FOOTER}</body>\n</html>\n')
    dest = ROOT / path / 'index.html'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding='utf-8')


TRAINER_READ = 'December 11, 2026'
is_trainer = lambda k: len(SRC[k]) > 2 and SRC[k][2] == 'trainer'


def sources_html(keys):
    trainer = any(is_trainer(k) for k in keys)
    items = ''.join(f'<li><a href="{esc(SRC[k][1])}" rel="noopener" target="_blank">{esc(SRC[k][0])}</a></li>' for k in keys)
    return (f'<h2>Sources</h2><ul>{items}</ul><p class="qa-note">NRHA pages read {CHECKED}. '
            + (f'Trainer articles and video pages read {TRAINER_READ}; the training methods are the named trainers\' own, not NRHA rules. ' if trainer else '')
            + 'ReiningHorses.ai is independent and not affiliated with NRHA. The NRHA Handbook controls if anything here differs.</p>')


VIDEO_JS = ('<script>document.querySelectorAll(".qa-video").forEach(function(b){b.addEventListener("click",function(){var f=document.createElement("iframe");'
            'f.src="https://www.youtube-nocookie.com/embed/"+b.dataset.id+"?autoplay=1&rel=0";f.title=b.dataset.title;'
            'f.allow="autoplay; encrypted-media; picture-in-picture; fullscreen";f.allowFullscreen=true;f.loading="lazy";b.replaceWith(f)})});</script>')


def videos_html(slug):
    vids = [v for v in VIDEOS.get(slug, []) if v.get('status') == 'approved']
    if not vids:
        return '', ''
    cards = ''.join(
        f'<div class="qa-video-card"><button type="button" class="qa-video" data-id="{v["id"]}" data-title="{esc(v["title"])}" aria-label="Play video: {esc(v["title"])}">'
        f'<img src="https://i.ytimg.com/vi/{v["id"]}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span class="qa-play" aria-hidden="true">&#9654;</span></button>'
        f'<p class="qa-video-title">{esc(v["title"])}<br><span>{esc(v["channel"])}</span></p></div>' for v in vids)
    return (f'<h2>Videos</h2><div class="qa-videos">{cards}</div><p class="qa-note">Videos play from YouTube and belong to the channels named. '
            'ReiningHorses.ai does not host or vouch for their content.</p>'), VIDEO_JS


def question_page(item, group):
    cat, slug, question, short, paras, keys, label = (item[k] for k in ('cat', 'slug', 'question', 'short', 'paras', 'keys', 'label'))
    path = f'qa/{cat}/{slug}/'
    idx = [x['slug'] for x in group].index(slug)
    near = (group[idx + 1:] + group[:idx])[:6]
    related = ''.join(f'<a href="/qa/{x["cat"]}/{x["slug"]}/">{esc(x["question"])}</a>' for x in near)
    vh, vjs = videos_html(slug)
    body = (f'<p class="qa-crumb"><a href="/qa/">Q&amp;A</a> &rsaquo; <a href="/qa/{cat}/">{esc(CATS[cat][0])}</a></p>'
            f'<article class="qa-card"><h1>{esc(question)}</h1><p class="qa-short">{esc(short)}</p>'
            + ''.join(p if p.startswith(('<ol', '<ul')) else f'<p>{p}</p>' for p in paras) + vh + sources_html(keys) + '</article>'
            f'<section class="qa-card qa-related"><h2 style="margin-top:0">More questions</h2>{related}</section>' + vjs)
    schema = [
        {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': question, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(short + ' ' + ' '.join(paras))}}]},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Q&A', 'item': f'{SITE}/qa/'},
            {'@type': 'ListItem', 'position': 2, 'name': CATS[cat][0], 'item': f'{SITE}/qa/{cat}/'},
            {'@type': 'ListItem', 'position': 3, 'name': question, 'item': f'{SITE}/{path}'}]}]
    page(label, short, path, body, schema, hero_title=esc(CATS[cat][0]), hero_sub=None)


def category_page(cat, group):
    title = CATS[cat][0] + ' Q&A'
    tr = any(is_trainer(k) for x in group for k in x['keys'])
    cands = [f'{CATS[cat][1]} {len(group)} sourced answers from NRHA publications.',
             f'{CATS[cat][1]} {len(group)} sourced answers from NRHA publications, on ReiningHorses.ai.',
             f'{CATS[cat][1]} {len(group)} sourced answers from NRHA publications, from Bridle & Bit Magazine.',
             f'{CATS[cat][1]} {len(group)} questions, each answered from NRHA publications and sourced.']
    if tr:
        cands = [c.replace('NRHA publications', 'NRHA and named trainers') for c in cands]
    desc = next((c for c in cands if 120 <= len(c) <= 160), None)
    assert desc, (cat, [len(c) for c in cands])
    path = f'qa/{cat}/'
    rows = ''.join(f'<a href="/qa/{x["cat"]}/{x["slug"]}/">{esc(x["question"])}</a>' for x in group)
    body = (f'<p class="qa-crumb"><a href="/qa/">Q&amp;A</a> &rsaquo; {esc(CATS[cat][0])}</p>'
            f'<section class="qa-card qa-related"><h1>{esc(CATS[cat][0])}</h1><p>{esc(CATS[cat][1])}</p>{rows}'
            f'<p class="qa-note">NRHA pages read {CHECKED}.{f" Trainer articles read {TRAINER_READ}." if tr else ""} ReiningHorses.ai is independent and not affiliated with NRHA.</p></section>')
    page(title, desc, path, body, [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Q&A', 'item': f'{SITE}/qa/'},
        {'@type': 'ListItem', 'position': 2, 'name': CATS[cat][0], 'item': f'{SITE}/{path}'}]}], hero_title=esc(CATS[cat][0]))


def hub_page(groups):
    total = sum(len(g) for g in groups.values())
    title = 'Reining Horse Questions and Answers'
    desc = f'{total} sourced reining answers: scoring, penalties, maneuvers, all NRHA patterns, equipment, classes, membership, history and records. From NRHA publications.'
    path = 'qa/'
    chips = ''.join(f'<a class="cat-link" href="/qa/{c}/">{esc(CATS[c][0])}</a>' for c in groups)
    sections = ''
    for cat, group in groups.items():
        rows = ''.join(f'<a data-s="{esc(x["question"].lower())}" href="/qa/{x["cat"]}/{x["slug"]}/">{esc(x["question"])}</a>' for x in group)
        sections += (f'<section class="qa-card qa-related qa-hub-section"><h2><a href="/qa/{cat}/">{esc(CATS[cat][0])}</a><span>{len(group)}</span></h2>'
                     f'<p class="qa-hub-desc">{esc(CATS[cat][1])}</p>{rows}</section>')
    body = (f'<section class="qa-card"><h1 style="font-size:1.3rem">Reining Horse Questions and Answers</h1>'
            f'<p>{total} short answers about reining, each tied to the 2026 NRHA Handbook or another NRHA page named under the answer. '
            'Where NRHA publishes no answer, nothing is stated, except for training methods, which cite named trainers\' published articles.</p>'
            '<label for="qa-search" class="qa-note">Find a question</label><input id="qa-search" class="qa-search" type="search" placeholder="Search questions" aria-controls="qa-results">'
            f'<p id="qa-count" class="qa-note" aria-live="polite">{total} questions</p></section><div id="qa-results">{sections}</div>'
            '<script>var qi=document.getElementById("qa-search");qi.addEventListener("input",function(){var t=qi.value.toLowerCase().trim(),n=0;'
            'document.querySelectorAll("#qa-results a[data-s]").forEach(function(r){var m=r.dataset.s.indexOf(t)>-1;r.hidden=!m;if(m)n++});'
            'document.querySelectorAll(".qa-hub-section").forEach(function(s){s.hidden=!s.querySelector("a[data-s]:not([hidden])")});'
            'document.getElementById("qa-count").textContent=n+" questions"});</script>')
    page(title, desc, path, body, [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'url': f'{SITE}/qa/', 'description': desc}],
         hero_title='Reining Horse <em>Q&amp;A</em>', hero_sub=f'{total} sourced answers across {len(groups)} categories')


def records(groups):
    out = []
    for cat, group in groups.items():
        for x in group:
            out.append({
                'id': f'{cat}/{x["slug"]}', 'category': CATS[cat][0], 'slug': x['slug'],
                'url': f'{SITE}/qa/{cat}/{x["slug"]}/', 'question': x['question'], 'answer_short': x['short'],
                'answer_full': ' '.join(plain(p) for p in x['paras']),
                'sources': [{'title': SRC[k][0], 'url': SRC[k][1], 'type': 'trainer' if is_trainer(k) else 'nrha'} for k in x['keys']],
                'videos': VIDEOS.get(x['slug'], [])})
    return out


def write_sitemap(groups):
    sm = ROOT / 'sitemap.xml'
    txt = sm.read_text(encoding='utf-8')
    blocks = re.findall(r'  <url>.*?</url>\n', txt, flags=re.S)
    keep = [b for b in blocks if '/qa/' not in b and '/qa.html' not in b]
    new = []

    def add(path, freq, prio):
        new.append(f'  <url>\n    <loc>{SITE}/{path}</loc>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n    <lastmod>{TODAY}</lastmod>\n  </url>\n')
    add('qa/', 'weekly', '0.8')
    for cat, group in groups.items():
        add(f'qa/{cat}/', 'monthly', '0.6')
        for x in group:
            add(f'qa/{cat}/{x["slug"]}/', 'monthly', '0.5')
    head = txt[:txt.index('  <url>')]
    sm.write_text(head + ''.join(keep) + ''.join(new) + '</urlset>\n', encoding='utf-8')


def build():
    slugs = [x['slug'] for x in QA]
    assert len(slugs) == len(set(slugs)), [s for s in slugs if slugs.count(s) > 1]
    qdir = ROOT / 'qa'
    if qdir.exists():
        shutil.rmtree(qdir)
    qdir.mkdir()
    (qdir / 'qa.css').write_text((ROOT / 'scripts/qa_base.css').read_text(encoding='utf-8') + EXTRA_CSS, encoding='utf-8')
    groups = {c: [x for x in QA if x['cat'] == c] for c in CATS}
    assert all(groups.values()), [c for c, g in groups.items() if not g]
    hub_page(groups)
    for cat, group in groups.items():
        category_page(cat, group)
        for item in group:
            question_page(item, group)
    recs = records(groups)
    (ROOT / 'tools').mkdir(exist_ok=True)
    (ROOT / 'tools/qa_records.json').write_text(json.dumps({'site': 'reininghorses.ai', 'count': len(recs), 'records': recs}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    write_sitemap(groups)
    print(f'Built {len(QA)} Q&A pages, {len(groups)} category pages and the /qa/ hub.')


if __name__ == '__main__':
    build()
