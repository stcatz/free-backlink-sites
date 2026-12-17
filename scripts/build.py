"""Build the bilingual directory from public CSV data with Python 3.10+."""
import argparse
import csv
import datetime as dt
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
F = ROOT / 'data/directories.csv'
SECTIONS = {
    'launch': ['Startup launches', '新品发布与创始人'],
    'software': ['Software & SaaS', '软件与 SaaS'],
    'web': ['Web & business', '网站与企业'],
    'ai': ['AI tools & services', 'AI 工具与服务'],
    'dev': ['Developers & open source', '开发者与开源'],
    'creative': ['Games & design', '游戏与设计'],
}
ACCESS = {
    'open': ['No account', '免注册'], 'account': ['Sign in', '需登录'],
    'verify': ['Email check', '邮件验证'], 'pitch': ['Email pitch', '邮件投稿'],
    'unknown': ['Unconfirmed', '登录待核'],
}
FIELDS = 'name section fit submit_url access challenge free_evidence note_en note_zh checked'.split()


def require(test, reason):
    if not test:
        raise ValueError(reason)


def valid_host(host):
    return re.fullmatch(r'[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}', host)


def link_host(url):
    u = urlsplit(url)
    require(u.scheme == 'https' and valid_host(u.netloc) and not (u.query or u.fragment)
            and re.fullmatch(r'/[a-zA-Z0-9./_~-]*', u.path), 'Expected a public HTTPS URL')
    return u.netloc.removeprefix('www.')


def validate(rows):
    require(rows and list(rows[0]) == FIELDS, 'CSV header mismatch')
    hosts, names = set(), set()
    for i, r in enumerate(rows, 2):
        require(len(r) == len(FIELDS) and all(isinstance(v, str) for v in r.values()), f'Row {i} shape')
        for key, v in r.items():
            require(v == v.strip() and not re.search(r'[\x00-\x1f<>`|]|^[=+@-]', v), f'Row {i} unsafe {key}')
            require(v, f'Row {i} missing {key}')
            require(key == 'submit_url' or '://' not in v, f'Row {i} unexpected link')
        h = link_host(r['submit_url'])
        require(h not in hosts and r['name'].casefold() not in names, f'Row {i} duplicate')
        hosts.add(h)
        names.add(r['name'].casefold())
        require(r['section'] in SECTIONS and r['access'] in ACCESS and r['challenge'] in {'seen','unknown'},
                f'Row {i} invalid category')
        require(re.fullmatch(r'[a-z0-9-]+( [a-z0-9-]+)*', r['fit']), f'Row {i} fit')
        require(re.search(r'\bfree\b|no payment|no fees', r['free_evidence'], re.I), f'Row {i} free evidence')
        require(re.search(r'[\u4e00-\u9fff]', r['note_zh']), f'Row {i} missing Chinese copy')
        require(dt.date.fromisoformat(r['checked']).isoformat() == r['checked'], f'Row {i} date')
    require(set(r['section'] for r in rows) == set(SECTIONS), 'Missing section')


def md(text):
    return re.sub(r'([\[\]*_\\])', r'\\\1', text)


def listing(section, rows, zh):
    suffix = '.zh-CN' if zh else ''
    title = SECTIONS[section][zh]
    other = f'{section}{"" if zh else ".zh-CN"}.md'
    cols = '投稿入口 | 免费原文 | 账号 | 条件与注意事项 | 核验日' if zh else (
        'Submit | Free option · page text | Access | Fit & caveats | Checked')
    intro = ('点击站名打开投稿页。引号内是免费选项的原文。「验证组件」表示页面上检测到相关标记。' if zh else
             'Open a site to check the quoted free option. A challenge marker may require a human.')
    lines = [f'[← {"首页" if zh else "Home"}](../README{suffix}.md) · '
             f'[{"English" if zh else "简体中文"}]({other}) · '
             f'[{"核验方法" if zh else "Method"}](../docs/method.md)', '', f'# {title} · {len(rows)}', '',
             intro, '', f'| {cols} |', '| --- | --- | --- | --- | --- |']
    for r in rows:
        acc = ACCESS[r['access']][zh]
        if r['challenge'] == 'seen':
            acc += ' · 验证组件' if zh else ' · Challenge marker'
        note = md(r['note_zh' if zh else 'note_en'])
        lines.append(f"| [{md(r['name'])}]({r['submit_url']}) | “{md(r['free_evidence'])}” | {acc} | "
                     f"{note} | {r['checked']} |")
    return '\n'.join(lines) + '\n'


def outputs(rows):
    yield 'skills/directory-submission/assets/directories.csv', F.read_text(encoding='utf-8')
    for section in SECTIONS:
        group = [r for r in rows if r['section'] == section]
        for zh in (False, True):
            yield f'lists/{section}{".zh-CN" if zh else ""}.md', listing(section, group, zh)
    page = (ROOT / 'scripts/view.html').read_text(encoding='utf-8')
    data = json.dumps(dict(rows=rows, sections=SECTIONS, access=ACCESS), ensure_ascii=False, separators=(',', ':'))
    yield 'index.html', page.replace('__DIRECTORIES__', data.replace('<', r'\u003c'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Validate without writing')
    args = parser.parse_args()
    with F.open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    validate(rows)
    stale = []
    for fn, text in outputs(rows):
        dest = ROOT / fn
        if args.check:
            if not dest.is_file() or dest.read_bytes() != text.encode():
                stale.append(fn)
        else:
            dest.write_bytes(text.encode())
    if stale:
        raise SystemExit('Out of date: ' + ', '.join(stale))
    print(f"{len(rows)} routes across {len(SECTIONS)} categories. OK.")


if __name__ == '__main__':
    main()
