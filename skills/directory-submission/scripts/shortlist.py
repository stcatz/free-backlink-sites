"""Read a directory snapshot locally. Never contacts a site or writes files."""
import argparse
import csv
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'directories.csv'
BROAD = {'product', 'website', 'software', 'app'}
STATES = {'planned', 'needs_human', 'uncertain', 'submitted', 'approved',
          'live', 'rejected', 'skipped', 'removed'}


def host(value, *, project=False):
    u = urlsplit(value if '://' in value else 'https://' + value)
    domain = (u.hostname or '').lower().removeprefix('www.')
    if (u.scheme not in {'http', 'https'} or u.netloc.lower() != u.hostname
            or not re.fullmatch(r'[a-z0-9-]+(?:\.[a-z0-9-]+)+', domain)
            or (project and (u.path.strip('/') or u.query or u.fragment))):
        raise ValueError('Expected a public hostname without credentials or parameters.')
    return domain


def family(domain):
    # Two distinct submission desks on one domain. Keep one in any one plan.
    return 'ignlab.net' if domain.endswith('.ignlab.net') else domain


def load(file):
    with Path(file).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def prior(file, domain):
    excluded = set()
    if file:
        with Path(file).open(encoding='utf-8-sig', newline='') as stream:
            reader = csv.DictReader(stream)
            if not {'project_host', 'submit_url', 'status'} <= set(reader.fieldnames or []):
                raise ValueError('Use the tracker template, including its header.')
            for row in reader:
                if not all(row.get(k) for k in ('project_host', 'submit_url', 'status')):
                    raise ValueError(f'Incomplete tracker row {reader.line_num}.')
                if row['status'].strip().lower() not in STATES:
                    raise ValueError(f'Unknown tracker status on row {reader.line_num}.')
                if host(row['project_host'].strip(), project=True) == domain:
                    excluded.add(family(host(row['submit_url'].strip())))
    return excluded


def select(rows, domain, tags, excluded=(), *, open_only=False):
    known = {tag for row in rows for tag in row['fit'].split()}
    if not tags or tags - known:
        raise ValueError('Choose explicit fit tags from --list-tags.')
    skipped = set(excluded) | {family(domain)}
    eligible = []
    for r in rows:
        matched = set(r['fit'].split()) & tags
        if not matched or (open_only and r['access'] != 'open'):
            continue
        rank = (not bool(matched - BROAD),
                {'open': 0, 'verify': 1, 'unknown': 2, 'account': 3, 'pitch': 4}[r['access']],
                r['challenge'] == 'seen')
        eligible.append((rank, r))
    result = []
    for _, r in sorted(eligible, key=lambda item: item[0]):
        key = family(host(r['submit_url']))
        if key not in skipped:
            result.append(r)
            skipped.add(key)
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--project', help='Public project hostname, e.g. mytool.example')
    ap.add_argument('--fit', nargs='+', help='Explicit eligible tags, separated by spaces (OR)')
    ap.add_argument('--list-tags', action='store_true')
    ap.add_argument('--tracker', type=Path, help='Optional local CSV, one row per prior attempt')
    ap.add_argument('--open-only', action='store_true', help='Explicit no-account routes only')
    ap.add_argument('--limit', type=int, default=5)
    ap.add_argument('--lang', choices=['en', 'zh'], default='en')
    ap.add_argument('--json', action='store_true')
    args = ap.parse_args()
    try:
        rows = load(DATA)
        if args.list_tags:
            for tag in sorted({t for r in rows for t in r['fit'].split()}):
                print(tag, '·', ', '.join(r['name'] for r in rows if tag in r['fit'].split()))
            return
        if not args.project or not args.fit or not 1 <= args.limit <= 100:
            ap.error('Supply --project, --fit and a limit between 1 and 100.')
        domain = host(args.project, project=True)
        items = select(rows, domain, set(args.fit), prior(args.tracker, domain),
                       open_only=args.open_only)[:args.limit]
    except (OSError, ValueError, csv.Error) as exc:
        ap.error(str(exc))
    if args.json:
        print(json.dumps(dict(mode='review', project=domain, tracker_used=bool(args.tracker),
                              candidates=items), ensure_ascii=False, indent=2))
        return
    zh = args.lang == 'zh'
    print(domain, '·', len(items), '·', '仅供复核，未提交' if zh else 'For review only. Nothing sent.')
    if not args.tracker:
        print('未提供台账，请先查重。' if zh else 'No tracker supplied. Check for prior submissions.')
    for n, r in enumerate(items, 1):
        print(f"{n}. {r['name']} [{r['fit']}] {r['submit_url']}")
        print(f"   {r['checked']} · {r['free_evidence']} · {r['access']}")
        print('  ', r['note_' + args.lang])
        if r['challenge'] == 'seen':
            print('   检测到验证组件' if zh else '   Challenge marker seen')


if __name__ == '__main__':
    main()
