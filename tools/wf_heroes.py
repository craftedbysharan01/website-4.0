# Hero infographics for the 32 workflow template pages.
# Facts and numbers come from each template's content (artifact LXmbRs1mLeC87CCncCW9zj);
# the visual design is ours (v717): white window card, shared parts below, css/wf.css "wfh-".
from html import escape as E

TONES = {'ok', 'warn', 'bad', 'mut', 'ink', 'info'}

def chip(t, tone='mut'):
    return f'<span class="wfh-chip wfh-{tone}">{E(t)}</span>'

def win(title, status, stone, body, note=None):
    n = f'<p class="wfh-note"><b>{E(note[0])}</b> {E(note[1])}</p>' if note else ''
    return (f'<div class="wfh"><div class="wfh-top"><span class="wf-dots" aria-hidden="true"><i></i><i></i><i></i></span></div>'
            f'<div class="wfh-hd"><span class="wfh-t">{E(title)}</span>{chip(status, stone)}</div>'
            f'<div class="wfh-bd">{body}</div>{n}</div>')

def stats(items):
    # items: (number, label, tone)
    return '<div class="wfh-stats">' + ''.join(
        f'<div><b class="wfh-{t}">{E(n)}</b><span>{E(l)}</span></div>' for n, l, t in items) + '</div>'

def cap(t):
    return f'<p class="wfh-cap">{E(t)}</p>'

def rows(items):
    # items: (title, sub, chip text, tone)
    out = ''
    for i, (t, s, c, tone) in enumerate(items):
        out += (f'<li style="--i:{i}"><span><b>{E(t)}</b>{f"<em>{E(s)}</em>" if s else ""}</span>{chip(c, tone) if c else ""}</li>')
    return f'<ul class="wfh-rows">{out}</ul>'

def hbars(items, maxv, fmt=None):
    # items: (label, value, tone, value text)
    out = ''
    for i, (l, v, tone, vt) in enumerate(items):
        w = max(1.5, abs(v) / maxv * 100)
        out += (f'<div class="wfh-hb" style="--i:{i}"><span>{E(l)}</span><i><s class="wfh-f-{tone}" style="width:{w:.1f}%"></s></i><b class="wfh-{tone}">{E(vt)}</b></div>')
    return f'<div class="wfh-hbs">{out}</div>'

def matrix(cols, rws, legend=None, lab='1.5fr'):
    # rws: (label, [(text, tone)])
    head = '<div class="wfh-mx__r wfh-mx__h"><span></span>' + ''.join(f'<span>{E(c)}</span>' for c in cols) + '</div>'
    body = ''
    for i, (l, cells) in enumerate(rws):
        body += f'<div class="wfh-mx__r" style="--i:{i}"><span>{E(l)}</span>' + ''.join(f'<i class="wfh-c-{t}">{E(x)}</i>' for x, t in cells) + '</div>'
    lg = ''
    if legend:
        lg = '<div class="wfh-lg">' + ''.join(f'<span><i class="wfh-c-{t}"></i>{E(x)}</span>' for x, t in legend) + '</div>'
    return f'<div class="wfh-mx" style="--n:{len(cols)};--lab:{lab}">{head}{body}</div>{lg}'

def steps(items):
    # items: (top, label, state) state: done / now / next
    out = ''.join(f'<li class="wfh-s-{st}" style="--i:{i}"><i></i><small>{E(a)}</small><b>{E(b)}</b></li>' for i, (a, b, st) in enumerate(items))
    return f'<ol class="wfh-steps" style="--n:{len(items)}">{out}</ol>'

def kv(items):
    return '<dl class="wfh-kv">' + ''.join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in items) + '</dl>'

def strip(n, marks, tone='bad'):
    return '<span class="wfh-strip" style="--n:%d">' % n + ''.join(
        f'<i class="{"wfh-c-" + tone if k in marks else ""}"></i>' for k in range(n)) + '</span>'

def dots(n, keep, tone='ink'):
    return '<span class="wfh-dots">' + ''.join(f'<i class="{"wfh-c-" + tone if k < keep else "wfh-o"}"></i>' for k in range(n)) + '</span>'

def vbars(items, maxv):
    # items: (value text, value, label, sub, tone)
    out = ''.join(f'<div style="--i:{i}"><b>{E(vt)}</b><i><s class="wfh-f-{t}" style="height:{max(2, v / maxv * 100):.1f}%"></s></i><span>{E(l)}</span><small>{E(s)}</small></div>'
                  for i, (vt, v, l, s, t) in enumerate(items))
    return f'<div class="wfh-vb" style="--n:{len(items)}">{out}</div>'

def split(a, b):
    return f'<div class="wfh-split"><div>{a}</div><div>{b}</div></div>'

def pad(x):
    return f'<div class="wfh-pad">{x}</div>'

H = {}

H['accessibility-testing'] = win('Book an appointment', 'Ready for review', 'ok',
    pad(cap('Automated scan: no errors found. Revolte tried each step three ways.')) +
    pad(matrix(['Keyboard', 'Screen reader', '400% zoom'], [
        ('Choose a service', [('Works', 'mut')] * 3),
        ('Pick a date', [('Fixed', 'ok'), ('Fixed', 'ok'), ('Works', 'mut')]),
        ('Enter your details', [('Works', 'mut')] * 3),
        ('Correct a mistake', [('Works', 'mut'), ('Fixed', 'ok'), ('Works', 'mut')]),
        ('Confirm', [('Works', 'mut'), ('Works', 'mut'), ('Fixed', 'ok')])],
        [('Worked from the start', 'mut'), ('Blocked, now fixed', 'ok')])) +
    stats([('4', 'places people got stuck', 'ink'), ('3', 'causes, all fixed', 'ok'), ('3', 'checks left for a person', 'ink')]))

H['api-and-integration-development'] = win('CRM-118 · Allow several phone numbers', 'Ready for review', 'ok',
    pad(cap('GET /customers/{id}: who depends on it') + hbars([('In the documentation', 2, 'mut', '2'), ('Found in code and traffic', 7, 'ink', '7')], 7)) +
    rows([('billing-service', 'Documented', 'Works', 'ok'), ('support-console', 'Documented', 'Fixed, works', 'ok'),
          ('notifications-worker', 'Found in code', 'Fixed, works', 'ok'), ('Mobile app 4.2 to 4.6', 'Found in traffic', 'Works', 'ok'),
          ('Nightly export · Logistics partner', 'Found in traffic', 'Works', 'ok'), ('Unknown key …7f2', 'Found in traffic', 'Needs an owner', 'warn')]))

H['cloud-resource-finops'] = win('Savings for November', 'Checked on the bill', 'ok',
    pad(hbars([('Suggested by cloud tools', 41200, 'mut', '$41,200'), ('Standby database, idle on purpose', -9400, 'bad', '−$9,400'),
               ('Extra capacity for exam weeks', -3200, 'bad', '−$3,200'), ('Already paid for in advance', -6100, 'bad', '−$6,100'),
               ('Worth doing', 22500, 'ink', '$22,500'), ('Moved to network charges, resized back', -1800, 'bad', '−$1,800'),
               ('On the invoice', 20700, 'ok', '$20,700')], 41200)),
    ('The biggest saving on the list was the standby database.', 'Removing it would have looked like a success until the day it was needed.'))

def diverge(items, maxv):
    out = ''
    for i, (l, v, vt) in enumerate(items):
        w = abs(v) / maxv * 50
        side = 'p' if v >= 0 else 'n'
        out += f'<div class="wfh-dv__r" style="--i:{i}"><span>{E(l)}</span><i><s class="wfh-dv-{side}" style="width:{w:.1f}%"></s></i><b class="wfh-{"ok" if v >= 0 else "bad"}">{E(vt)}</b></div>'
    return f'<div class="wfh-dv">{out}</div>'

H['data-pipeline-development'] = win('FIN-76 · Count refunds in the month they happen', 'Explained', 'ok',
    pad(cap('Net revenue: how each month changes') + diverge([('July', 28800, '+$28,800'), ('August', 4100, '+$4,100'), ('September', -6300, '−$6,300'), ('October', -26600, '−$26,600')], 28800)) +
    stats([('$5,068,500', 'total before', 'ink'), ('$5,068,500', 'total after', 'ink'), ('$0', 'unexplained', 'ok')]))

def lanes(items, ticks):
    out = ''
    for i, (l, segs) in enumerate(items):
        out += f'<div class="wfh-ln__r" style="--i:{i}"><span>{E(l)}</span><i>' + ''.join(
            f'<s class="wfh-c-{t}" style="left:{a}%;width:{b - a}%">{E(x)}</s>' for a, b, x, t in segs) + '</i></div>'
    tk = '<div class="wfh-ln__t"><span></span><i>' + ''.join(f'<em style="left:{p}%">{E(x)}</em>' for p, x in ticks) + '</i></div>'
    return f'<div class="wfh-ln">{out}{tk}</div>'

H['database-migration'] = win('Oracle to PostgreSQL', 'Switched, way back open', 'ok',
    pad(lanes([('Old', [(0, 45, 'In charge', 'ink'), (45, 100, 'Following', 'mut')]),
               ('New', [(0, 45, 'Following', 'mut'), (45, 100, 'In charge', 'ink')]),
               ('Way back', [(45, 100, 'Open until you close it', 'ok')])],
              [(0, 'Nov 29'), (45, 'Dec 13, switch'), (100, 'Jan 3')])) +
    stats([('94 s', 'pause for users', 'ink'), ('412,806,114', 'rows, all matching', 'ok')]),
    ('Every row matched.', 'The new database sees “empty” and “missing” as different things. A real day’s work showed it before the switch.'))

H['documentation-refresh'] = win('Getting started with the Forecast API', 'Last edited 9 days ago', 'mut',
    rows([('“You can make 100 requests a minute.”', 'Matches the limit in the settings', 'True', 'ok'),
          ('“Send your key in the X-Key header.”', 'Out of date since June', 'Page corrected', 'warn'),
          ('“Run the setup script, then open the map.”', 'Tried it: a step was missing between the two', 'Step added', 'warn'),
          ('“Keys expire after 90 days.”', 'The code never expires them', 'Asked the owner', 'bad')]),
    ('On the last one, the page was right and the code was wrong.', 'Changing the page to match would have hidden a security problem.'))

def striprows(items):
    out = ''
    for i, (l, marks, c, tone) in enumerate(items):
        out += f'<li style="--i:{i}"><div><b>{E(l)}</b>{chip(c, tone)}</div>{strip(40, marks)}</li>'
    return f'<ul class="wfh-sr">{out}</ul>'

H['flaky-test-triage'] = win('orders-service · 9 unstable tests', 'All explained or owned', 'ok',
    pad(cap('Last 40 runs of each test. Red is a failure.') + striprows([
        ('Uses a voucher only once', [22], 'Product bug', 'bad'),
        ('Sends a receipt after payment', [4, 14, 26, 36], 'Test repaired', 'ok'),
        ('Saves a stock update', [11], 'Environment', 'warn'),
        ('Creates an invoice PDF', [33], 'Parked to Jan 12', 'mut')])),
    ('The voucher test was right.', 'One customer could use the same voucher twice.'))

H['framework-upgrades'] = win('Staff scheduling service', '2 of 3 steps released', 'ok',
    pad(steps([('Start', 'Java 11, Boot 2.7', 'done'), ('Step 1', 'Java 17', 'done'), ('Step 2', 'Boot 3.5', 'done'), ('Step 3', 'Boot 4.1', 'next')])) +
    pad(cap('Step 2: the same 12,000 requests on the old and new version') + kv([('Tests passed', '1,420 of 1,420'), ('Answers that changed unexpectedly', '55, now 0')])),
    ('Every test passed, but six nurse station screens would have stopped loading.', 'The new version no longer accepted the address they use.'))

H['full-stack-feature-development'] = win('AUD-57 · Export the audit log', 'Ready for review', 'ok',
    pad(cap('Acceptance tests per criterion, by layer') + matrix(['Data', 'API', 'Screen'], [
        ('Admins can export the filtered log', [('2', 'mut'), ('2', 'mut'), ('1', 'mut')]),
        ('Only admins can export', [('', 'o'), ('2', 'mut'), ('1', 'mut')]),
        ('Large exports don’t block the page', [('', 'o'), ('2', 'mut'), ('2', 'mut')]),
        ('Times are in UTC', [('', 'o'), ('1', 'mut'), ('', 'o')]),
        ('Formulas can’t run when opened', [('', 'o'), ('1', 'mut'), ('', 'o')])])) +
    stats([('#482', 'pull request, 11 files', 'mut'), ('14 of 14', 'acceptance tests pass', 'ok')]))

H['incident-management'] = win('Parcel lockers won’t open', 'Started 14:02', 'mut',
    stats([('21 min', 'until users were back', 'ok'), ('2 h 14 min', 'until the cause was confirmed', 'ink')]) +
    pad(cap('Ideas about the cause')) +
    rows([('The release at 13:40', 'Lockers without it failed too', 'Ruled out 14:11', 'mut'),
          ('The mobile network', 'Other devices on it were fine', 'Ruled out 14:13', 'mut'),
          ('The message store is full', 'Cleared, and it filled again', 'Confirmed 16:16', 'ok')]),
    ('The first idea looked right, and it was wrong.', 'People collected parcels with offline codes for almost two hours.'))

H['legacy-code-migration'] = win('Rule 88 of 163', 'Keep', 'ok',
    '<pre class="wfh-code">* CHG 06/91\nIF JOIN-DATE &lt; 19870401\n   ADD 0.50 TO RATE-PCT\nEND-IF</pre>' +
    pad(cap('What it means') + '<p class="wfh-big">Members who joined before April 1, 1987 get an extra half a percent.</p>') +
    pad(kv([('In any document', 'No'), ('Affects today', '312 people'), ('Why it’s there', 'A promise made when two pension funds merged')])),
    ('The code knew what. Only a person knew why.', 'The pensions manager confirmed that it stays.'))

def phones(items):
    out = ''
    for i, (title, lines, btn, lab, dev) in enumerate(items):
        ls = ''.join(f'<em class="{c}">{E(t)}</em>' for t, c in lines)
        out += f'<div class="wfh-ph" style="--i:{i}"><div class="wfh-ph__s"><b>{E(title)}</b>{ls}<span>{E(btn)}</span></div><p><b>{E(lab)}</b>{E(dev)}</p></div>'
    return f'<div class="wfh-phs">{out}</div>'

H['mobile-app-development'] = win('EXP-233 · Scan a receipt', 'Ready for review', 'ok',
    pad(phones([('Lunch $42.10', [('Receipt', 'img')], 'Save', 'Largest text', 'iPhone SE, iOS 18'),
                ('Lunch', [('$42.10', ''), ('Saved on this phone. It uploads when you’re online.', 'warn')], 'Done', 'No connection', 'Galaxy A12, Android 12'),
                ('Camera is off', [('Turn it on in Settings, or add a photo you already have.', '')], 'Choose a photo', 'Camera refused', 'Pixel 9, Android 16')])) +
    stats([('33 of 35', 'checks pass', 'ok'), ('2', 'couldn’t be tested, listed for you', 'warn')]))

H['open-source-compliance'] = win('Thermostat 5.3 · License check', '1 of 1,148 packages', 'mut',
    pad('<p class="wfh-big">image-codec 4.2</p>' + cap('GPL-3.0 license, used in four places')) +
    rows([('Thermostat software', 'Sold inside a device', 'Blocked', 'bad'), ('Phone app', 'Downloaded by customers', 'Blocked', 'bad'),
          ('Cloud service', 'Runs on your own servers', 'Legal review', 'warn'), ('Factory test tool', 'Never leaves the company', 'Allowed', 'ok')]),
    ('Replaced in the device and the app.', 'The new package has a license your policy allows.'))

PERF_SVG = ('<svg class="wfh-chart" viewBox="0 0 320 150" aria-hidden="true">'
            '<rect x="30" y="70" width="270" height="60" class="wfh-zone"/>'
            '<line x1="30" y1="70" x2="300" y2="70" class="wfh-lim"/>'
            '<line x1="232" y1="14" x2="232" y2="130" class="wfh-peak"/>'
            '<path d="M30 126 C120 124 150 118 170 70 C176 50 180 30 184 14" class="wfh-l1"/>'
            '<path d="M30 128 C200 127 250 122 278 70 C284 52 288 32 292 14" class="wfh-l2"/>'
            '<line x1="30" y1="130" x2="300" y2="130" class="wfh-ax"/>'
            '<text x="26" y="74" text-anchor="end">0.8 s</text>'
            '<text x="236" y="24">Expected peak, 900</text>'
            '<text x="30" y="144">0</text><text x="120" y="144">400</text><text x="210" y="144">800</text><text x="300" y="144" text-anchor="end">1,200 req/s</text>'
            '</svg>')

H['performance-testing'] = win('Student portal 8.2 · Results day', 'Ready for the peak', 'ok',
    pad(PERF_SVG + '<div class="wfh-lg"><span><i class="wfh-c-bad"></i>As built</span><span><i class="wfh-c-ink"></i>After the fix</span><span><i class="wfh-c-okl"></i>Under 0.8 s</span></div>') +
    stats([('595 → 1,105', 'requests a second within the limit', 'ok'), ('23%', 'room above the expected peak', 'ink')]),
    ('What gave way first:', 'the results page held a database connection for too long.'))

def gantt(label, total, segs, scale):
    s = ''.join(f'<s class="wfh-c-{t}" style="left:{a / scale * 100:.1f}%;width:{(b - a) / scale * 100:.1f}%" title="{E(n)}"></s>' for a, b, n, t in segs)
    return f'<div class="wfh-gt"><div><b>{E(label)}</b><em>{E(total)}</em></div><i>{s}</i></div>'

def stagegantt(label, total, segs, scale):
    rows_ = ''.join(f'<div class="wfh-sg__r" style="--i:{i}"><span>{E(n)}</span><i><s class="wfh-c-{t}" style="left:{a / scale * 100:.1f}%;width:{max(.8, (b - a) / scale * 100):.1f}%"></s></i></div>' for i, (a, b, n, t) in enumerate(segs))
    return f'<div class="wfh-sg"><div class="wfh-sg__h"><b>{E(label)}</b><em>{E(total)}</em></div>{rows_}</div>'

H['pipeline-optimisation'] = win('checkout-web · CI on every pull request', '40 of 40 still caught', 'ok',
    pad(split(stagegantt('Before', '31 min', [(0, 2, 'Setup', 'ink'), (2, 5, 'Type check', 'ink'), (5, 6.5, 'Lint', 'ink'), (6.5, 14, 'Unit tests', 'ink'), (14, 17, 'Security scan', 'ink'), (17, 23, 'Build', 'ink'), (23, 31, 'End-to-end', 'ink')], 31),
              stagegantt('After', '10 min', [(0, 0.6, 'Setup', 'ink'), (0.6, 3, 'Type check', 'mut'), (0.6, 2, 'Lint', 'mut'), (0.6, 8, 'Unit tests', 'mut'), (0.6, 3.5, 'Security scan', 'mut'), (0.6, 2.4, 'Build', 'ink'), (2.4, 6.2, 'End-to-end 1', 'ink'), (6.2, 10, 'End-to-end 2', 'ink')], 31)) +
        '<div class="wfh-lg"><span><i class="wfh-c-ink"></i>Sets the wait</span><span><i class="wfh-c-mut"></i>Runs alongside, doesn’t add to the wait</span></div>') +
    stats([('31 → 10 min', 'wait on every pull request', 'ok'), ('40 of 40', 'known bugs still caught', 'ink')]))

H['automated-production-support'] = win('Support ticket', 'Solved in 26 minutes', 'ok',
    pad(cap('From a rental agency, 15:10') + '<p class="wfh-big">“Our tenant can’t sign the agreement, and she moves in tomorrow.”</p>') +
    pad(cap('Same cause, different words')) +
    rows([('“The link doesn’t work”', 'Sep 22', 'Sent again', 'mut'), ('“It says already signed”', 'Oct 9', 'Sent again', 'mut'),
          ('“Tenant can’t find the document”', 'Nov 3', 'Sent again', 'mut'), ('and 8 more tickets', '', 'Sent again', 'mut')]) +
    stats([('23', 'agreements affected that hadn’t asked for help', 'warn')]),
    ('Eleven tickets were each solved by sending the document again.', 'Correcting a tenant’s name cancels the invitation to sign.'))

H['regression-test-automation'] = win('PR 482 · Free shipping from $75', 'Ready for review', 'ok',
    pad('<div class="wfh-dr"><span>Planted bugs caught before</span>' + dots(12, 4, 'ink') + '<b>4 of 12</b></div>'
        '<div class="wfh-dr"><span>Caught now</span>' + dots(12, 11, 'ok') + '<b class="wfh-ok">11 of 12</b></div>') +
    rows([('An order of exactly $75.00 ships free', 'Failed when the limit moved by a cent', 'Kept', 'ok'),
          ('An $80 order with a $10 coupon pays for shipping', 'Failed when the coupon was ignored', 'Kept', 'ok'),
          ('Returns a shipping price for a valid order', 'Passed with every bug in place', 'Thrown away', 'mut')]),
    ('14 tests written, 6 kept.', 'Line coverage was already 94%.'))

H['release-notes-generation'] = win('What’s new in version 8.4', 'Every line checked', 'ok',
    '<div class="wfh-call"><small>Please check before January 6</small><b>Dates in exported files look different.</b><span>12/16/26 becomes 2026-12-16. Found in a change called “Tidy up date helpers”.</span></div>' +
    rows([('Send vaccination reminders by text message', '', 'New', 'ink'), ('Print a pet’s full history on one page', '', 'New', 'ink'),
          ('Weights in pounds no longer round down', '', 'Fixed', 'ok'), ('Repeat prescriptions show the right vet', '', 'Fixed', 'ok')]) +
    stats([('3', 'held back, not switched on', 'mut'), ('1', 'fix sent back', 'warn'), ('38', 'internal changes left out', 'mut')]))

H['requirement-grooming-and-decomposition'] = win('Epic ORD-312 · Jira', 'Ready for review', 'ok',
    pad('<p class="wfh-quote">“Let customers <mark class="wfh-m1">change their delivery address</mark> <mark class="wfh-m2">after they place an order</mark>, so <mark class="wfh-m3">support stops doing it by hand</mark>.”</p>') +
    rows([('Change their delivery address', 'Tax and fraud checks run only once, on the original address', 'Found in code', 'mut'),
          ('After they place an order', 'Until when? Sent to the product owner with two options', 'Decision', 'warn'),
          ('Support stops doing it by hand', 'Support still needs to see who changed what', 'Became a story', 'ok')]) +
    stats([('6', 'stories', 'ink'), ('24', 'criteria, each with a source', 'ink'), ('2', 'decisions made by people', 'warn')]))

def outage(label, total, mins, goal, scale):
    return (f'<div class="wfh-gt"><div><b>{E(label)}</b><em>{E(total)}</em></div><i>'
            f'<s class="wfh-c-bad" style="left:0;width:{mins / scale * 100:.1f}%"></s>'
            f'<s class="wfh-c-okl" style="left:{mins / scale * 100:.1f}%;right:0;width:auto"></s>'
            f'<u style="left:{goal / scale * 100:.1f}%"></u></i></div>')

H['resilience-testing'] = win('Airline check-in · Main database fails', 'Recovers in time', 'ok',
    pad(outage('First test', '14:20 to recover', 14.33, 5, 16) + outage('After the fix', '2:10 to recover', 2.17, 5, 16) +
        '<div class="wfh-lg"><span><i class="wfh-c-bad"></i>Check-ins failing</span><span><i class="wfh-c-okl"></i>Working</span><span><i class="wfh-goal"></i>5-minute goal</span></div>') +
    stats([('48 s', 'until the backup was ready', 'ink'), ('14 min', 'people still waited, first test', 'bad')]),
    ('The backup was ready in 48 seconds.', 'Every kiosk tried to reconnect at once.'))

def numlist(items):
    out = ''.join(f'<li class="{"wfh-hi" if hi else ""}" style="--i:{i}"><i>{i + 1}</i><b>{E(t)}</b>{chip(c, "warn" if hi else "mut")}</li>' for i, (t, c, hi) in enumerate(items))
    return f'<ol class="wfh-nl">{out}</ol>'

H['production-support-runbook-generation'] = win('Runbook: the live stream is silent', 'Rehearsed', 'ok',
    numlist([('See which stations are silent', 'She told us', 0), ('Listen to the standby first', 'Only in the record', 1),
             ('Move listeners to the standby', 'She told us', 0), ('Wait 90 seconds', 'Only in the record', 1),
             ('Check the sound on a phone', 'Only in the record', 1), ('Restart the main stream', 'She told us', 0),
             ('Move listeners back', 'She told us', 0), ('Tell the studio', 'She told us', 0)]),
    ('The expert described five steps. She does eight.', 'The other three were so familiar she forgot to mention them.'))

H['sbom-maintenance'] = win('Elevator controller', '4 versions in use', 'mut',
    pad(cap('A hospital asks') + '<p class="wfh-big">“A flaw was found in a network package. Are our elevators affected?”</p>') +
    pad(hbars([('7.1 · 2026', 2310, 'mut', '2,310 · Not inside'), ('6.4 · 2024', 3880, 'mut', '3,880 · Not inside'),
               ('5.2 · 2021', 1140, 'bad', '1,140 · Affected'), ('4.8 · 2018', 270, 'mut', '270 · Older copy, safe')], 3880)),
    ('The code today says no. Version 5.2 says yes.', 'The package was removed in 2023, but 1,140 elevators still run it.'))

H['security-testing-and-remediation'] = win('claims-portal · Security review', '37 fixed, 1 accepted', 'ok',
    pad(hbars([('Findings from three scanners', 214, 'mut', '214'), ('An attacker could reach', 38, 'warn', '38'), ('Causes to fix', 9, 'ink', '9')], 214) +
        cap('Plus 6 places the scanners missed.')) +
    pad(cap('Can one customer open another’s claim documents?') +
        matrix(['Scanner says', 'Attack says'], [('First fix', [('Clean', 'mut'), ('Still open', 'bad')]), ('Second fix', [('Clean', 'mut'), ('Blocked', 'ok')])])))

def daybar(label, total, segs):
    s = ''.join(f'<s class="wfh-c-{t}" style="left:{a / 24 * 100:.2f}%;width:{(b - a) / 24 * 100:.2f}%"></s>' for a, b, t in segs)
    return f'<div class="wfh-gt"><div><b>{E(label)}</b><em>{E(total)}</em></div><i>{s}</i></div>'

H['snowflake-cost-optimisation'] = win('Train punctuality board', '98% fewer credits', 'ok',
    pad(daybar('Before', '720 hours paid in a month', [(0, 24, 'bad')]) +
        daybar('After', '15 hours paid', [(h, h + 0.25, 'ink') for h in [7 + k * 0.5 for k in range(22)]]) +
        '<div class="wfh-ax"><span>00:00</span><span>06:00</span><span>12:00</span><span>18:00</span><span>24:00</span></div>'
        '<div class="wfh-lg"><span><i class="wfh-c-bad"></i>Awake, paid</span><span><i class="wfh-c-ink"></i>Awake for a refresh</span></div>'),
    ('One 2-second query kept a warehouse awake all month.', 'It ran every minute. People look at the board on weekdays, in working hours.'))

M = {'w': ('', 'ok'), 'x': ('', 'warn'), 'd': ('', 'o'), 'n': ('', 'mut')}
H['soc-2-evidence-capture'] = win('SOC 2 · July to December', '6 exceptions, all explained', 'mut',
    pad(matrix(['J', 'A', 'S', 'O', 'N', 'D'], [
        ('Changes reviewed before release', [M[c] for c in 'wxwxww']),
        ('Access removed when people leave', [M[c] for c in 'wwxwww']),
        ('Access reviewed every quarter', [M[c] for c in 'nnwnnw']),
        ('Backup restored every month', [M[c] for c in 'wwwwwd']),
        ('Serious incidents followed up', [M[c] for c in 'wnwwwn'])],
        [('Worked', 'ok'), ('Exception', 'warn'), ('Due', 'o'), ('Nothing due', 'mut')], '2.4fr')),
    ('Seven releases weren’t in the pull request list.', 'Starting from production found them all.'))

def options(items):
    out = ''
    for i, (name, flow, facts, verdict, tone, pick) in enumerate(items):
        fl = '<span class="wfh-fl">' + '<i>→</i>'.join(f'<em>{E(x)}</em>' for x in flow) + '</span>'
        out += (f'<div class="{"wfh-pick" if pick else ""}" style="--i:{i}"><small>Option {"ABC"[i]}</small><b>{E(name)}</b>{fl}'
                + kv(facts) + chip(verdict, tone) + '</div>')
    return f'<div class="wfh-opts">{out}</div>'

H['solution-blueprint'] = win('INV-208 · Stop overselling during sales', 'Ready to decide', 'ok',
    options([('Hold stock in the existing database', ['Checkout', 'Inventory', 'Stock DB'], [('Oversold in test', '0'), ('Checkout wait, p95', '96 ms'), ('Services changed', '2')], 'Recommended', 'ok', 1),
             ('Hold stock in an in-memory store', ['Checkout', 'Hold store'], [('Oversold in test', '11, after a restart'), ('Checkout wait, p95', '38 ms'), ('Services changed', '3 + a store')], 'Ruled out by a test', 'bad', 0),
             ('Queue purchases for each item', ['Checkout', 'Queue', 'Worker'], [('Oversold in test', '0'), ('Checkout wait, p95', '1.2 s'), ('Services changed', '4')], 'Works, but slower', 'mut', 0)]))

def mapping(a, b, items):
    out = ''.join(f'<li style="--i:{i}"><span class="{"wfh-x" if t == "x" else ""}">{E(l)}</span><i>→</i><span class="wfh-r-{t}">{E(r)}</span></li>' for i, (l, r, t) in enumerate(items))
    return f'<div class="wfh-map"><div class="wfh-map__h"><span>{E(a)}</span><i></i><span>{E(b)}</span></div><ul>{out}</ul></div>'

H['test-case-migration'] = win('Pay with a saved card', 'Every check kept', 'ok',
    pad(mapping('Old test, Selenium', 'New test, Playwright', [('Total is $48.50', 'Total is $48.50', 's'), ('Pay button can be clicked', 'Built into the click', 's'),
            ('Order number appears', 'Order number appears', 's'), ('Order status is Paid', 'Order status is Paid', 'ok'),
            ('Receipt email is sent', 'Receipt email is sent', 's'), ('Wait 3 seconds', 'Not needed', 'x')])),
    ('One check was weaker in the first draft.', 'It looked for any order status, not for Paid. Fixed before review.'))

def dotrows(items):
    out = ''
    for i, (l, n, k, t) in enumerate(items):
        out += f'<div class="wfh-dr" style="--i:{i}"><span>{E(l)}</span>{dots(n, k, "ink")}<b class="{"wfh-warn" if n == 1 else ""}">{E(t)}</b></div>'
    return out

H['test-case-rationalisation'] = win('Refunds · what could go wrong', 'All 5 risks covered', 'ok',
    pad(dotrows([('Wrong amount refunded', 9, 3, '9 → 3'), ('Refunded twice', 6, 2, '6 → 2'), ('Refund allowed after 90 days', 4, 2, '4 → 2'),
                 ('Sent to the wrong card', 1, 1, 'Only test'), ('Wrong amount in yen', 1, 1, 'Only test')]) +
        '<div class="wfh-lg"><span><i class="wfh-c-ink"></i>Kept</span><span><i class="wfh-o"></i>Retired</span><span>Each dot is one test</span></div>'),
    ('The yen test looked like a duplicate.', 'It’s the only one that would notice a refund 100 times too large.'))

def chain(items):
    out = ''.join(f'<li class="wfh-k-{t}" style="--i:{i}"><b>{E(l)}</b>{chip(s, t)}</li>' for i, (l, s, t) in enumerate(items))
    return f'<ol class="wfh-chain">{out}</ol>'

H['vapt-testing-and-remediation'] = win('Payroll portal · Test report', 'Ready for retest', 'ok',
    pad(cap('Three smaller findings made one serious route') + chain([('Staff directory shows work emails', 'Low', 'mut'), ('No limit on password reset codes', 'Medium', 'warn'),
                                                                     ('Reset sends no notice to the owner', 'Low', 'mut'), ('Take over someone’s payroll account', 'Critical', 'bad')])) +
    stats([('14', 'findings', 'ink'), ('12', 'ready for retest', 'ok'), ('1', 'disputed', 'warn'), ('1', 'accepted', 'mut')]))

def checks(items):
    out = ''.join(f'<li style="--i:{i}"><i class="wfh-ck-{"y" if y else "n"}">{"✓" if y else "✕"}</i><span><b>{E(t)}</b><em>{E(s)}</em></span></li>' for i, (y, t, s) in enumerate(items))
    return f'<ul class="wfh-cks">{out}</ul>'

H['vendor-code-assessment'] = win('Museum visitor app · Final delivery', 'Not ready to accept', 'warn',
    split(stats([('A', 'automatic code quality score', 'ok')]), stats([('2 of 5', 'things your team can do alone', 'bad')])) +
    pad(cap('Without the vendor, can your team…')) +
    checks([(1, 'Understand it?', 'Clear structure, sensible names'), (0, 'Build it?', 'Two packages come from the vendor’s own server'),
            (1, 'Change it and test it?', 'A new ticket type took 3 hours, once it could be built'), (0, 'Release it?', 'The app store account belongs to the vendor'),
            (0, 'Recover it?', 'No one has written down how')]),
    ('The code is good. You still couldn’t run it alone.', 'The vendor’s server goes when the contract ends, on January 29.'))

H['vulnerability-remediation'] = win('Document reader flaw · 41 repositories', 'Closed', 'ok',
    pad(cap('Services still running the old version') + vbars([('58', 58, 'Found', 'Mon 09:10', 'mut'), ('57', 57, 'One tried', 'Mon 14:00', 'mut'),
            ('45', 45, 'Exposed done', 'Mon 19:30', 'mut'), ('3', 3, 'All merged', 'Tue 16:00', 'bad'), ('0', 0, 'Checked', 'Wed 11:00', 'ok')], 58)),
    ('On Tuesday every pull request was merged, and three services were still at risk.', 'Two ran in a backup site. One hadn’t been released since August.'))

H['aws-well-architected-review'] = win('State park campsite booking', 'Revisit', 'warn',
    pad(cap('A choice your team made') + '<p class="wfh-big">Keep the database in one Availability Zone</p>') +
    split(pad(cap('March 2023') + '<ul class="wfh-bul"><li>Used by 30 rangers</li><li>Paper forms as a backup</li><li>An hour offline was fine</li></ul>'),
          pad(cap('Today') + '<ul class="wfh-bul wfh-now"><li>Open to the public</li><li>No paper forms</li><li>41,000 people arrive when booking opens</li></ul>')) +
    stats([('14', 'choices to keep', 'ok'), ('3', 'to revisit', 'warn'), ('19', 'gaps to fix', 'bad')]),
    ('It wasn’t a mistake in 2023.', 'The system changed around it, and nothing prompted anyone to look again.'))
