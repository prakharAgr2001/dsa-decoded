"""Compact interview reels: series(id, name, role line, extra line, tag, [(narration, header, [lines])], recap).
Line = 'text|cue|style' (cue + style optional). Style letters: b/k/r/g colour, upper case = bold. Without a cue, the line appears when its first matching word is spoken.
Sizes shrink to fit width and height. Rules: company, style and questions only; no verdicts, no candidate story."""
import re
from engine.iespec import L, epd, make, IG_HANDLE
C = dict(b='blue', k='blk', r='red', g='grn'); N = '\u00a0'
nz = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def fit(t, cap): return min(cap, int(1720 / max(1, len(re.sub(r'[\[\]]', '', t)))))
def scene(text, head, lines, cap=92):
    toks = [nz(w) for w in text.split()]; js = [re.sub(r"[^a-z0-9%'-]", '', w.lower()) for w in text.split()]; pos = -1; out = []
    for ln in lines:
        if not ln: out.append(L(N, 0, 'blk', 24)); continue
        p = ln.split('|') + ['', '']; t, cue, st = p[0], p[1], p[2] or 'b'
        i = None
        if cue: assert nz(cue) in toks, (cue, text); i = next((k for k in range(max(pos, 0), len(toks)) if toks[k] == nz(cue)), None)
        else:
            for w in re.split(r'[\s/,+·]+', t):
                if len(nz(w)) > 2: i = next((k for k in range(pos + 1, len(toks)) if toks[k] == nz(w)), None)
                if i is not None: break
        if i is not None: pos = i
        at = .05 if pos < 0 else f'{js[pos]}#{js[:pos + 1].count(js[pos])}'
        t = re.sub(r'^ +', lambda m: N * len(m.group()), t)
        out.append(L(t, at, C[st.lower()], fit(t, cap), b=st.isupper()))
    h = sum(x['s'] * 1.45 for x in out)
    if h > 830:
        for x in out: x['s'] = int(x['s'] * 830 / h)
    return dict(vis=False, y0=520, h=dict(t=head, at=.02, s=min(74, int(74 * 25 / max(25, len(head)))), c='red'), lines=out)
def series(id, name, role, extra, tag, hook, S, recap, short=None):
    short = short or name; words = ('What ' + name).split(); a, b = ('What', name) if len(name) > 9 else ('What ' + name, None)
    ls = [L(a, .05, 'blk', fit(a, 138), b=True)] + ([L(b, .15, 'blk', fit(b, 138), b=True)] if b else []) + [L('[asks]' if ' asks ' in hook else '[asked]', .35, 'red', 150, b=True), L(role, .9, 'blue', fit(role, 92)), L(extra, 1.4, 'grn', fit(extra, 88), b=True)]
    end = f'Save this before your {short} interview. Which company should I cover next?'
    rl = [L(re.sub(r'^ +', lambda m: N * 5, t), round(.15 + .1 * k, 2), 'blue' if t[0] == ' ' else 'blk', fit(t, 54), b=t[0] != ' ') for k, t in enumerate(recap)]
    rl += [L('Next company? Comment ↓', 'company', 'red', 62, b=True), L('@' + IG_HANDLE, 'next', 'gry', 46)]
    full = [(hook, dict(vis=False, y0=430, lines=ls))] + [(t, scene(t, h, l)) for t, h, l in S] + [(end, dict(vis=False, y0=400, h=dict(t='SAVE THIS', at=.02, s=96, c='red'), lines=rl))]
    NAR, NB = make(full); NB['top'] = [short.upper() if len(name) > 14 else name.upper(), tag]
    for sc in (NB['scenes'][0], NB['scenes'][-1]): sc['notop'] = True
    EP = epd(id, f'{short} interview', 'Interview experience', 'Medium', nz(short), hook=tag, cover_t=4.5, tail=1.8)
    return EP, NAR, NB
