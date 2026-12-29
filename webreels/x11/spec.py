from engine.iespec import *
# Source: interview experience text pasted by the page owner on 2026-12-29 (Paytm, Senior Software Engineer, 3+ yrs, Java/Spring Boot).
# Original post URL not given, so no source is named on screen. Offer: 23.5 LPA fixed (+1.5 bonus +0.5 gratuity); previous fixed 18 LPA; 23.5/18 = +30.6%.
EP = epd('X11', 'Paytm SSE interview', 'Interview experience', 'Medium', 'paytm-sse', hook='3+ years · ₹23.5 LPA fixed', cover_t=5.5, tail=1.8)
S = [
 ("Here's what Paytm asked an engineer with three plus years of experience, for a package of twenty-three point five lakhs fixed.",
  dict(vis=False, notop=True, y0=430, lines=[L('What Paytm', .05, 'blk', 160, b=True), L('asked', .25, 'red', 160, b=True), L('3+ years experience', 'three', 'blue', 98), L('[₹23.5 LPA fixed]', 'package', 'grn', 120, b=True)])),
 ('The role: senior software engineer. Four rounds.',
  dict(vis=False, y0=560, lines=[L('Senior Software', 'senior', 'blk', 112, b=True), L('Engineer', 'engineer', 'blk', 112, b=True), L('\u00a0', 0, 'blk', 30), L('4 rounds', 'four', 'red', 130, b=True, circ='red')])),
 ('Round one: projects, DSA and Java. They went deep into his current work. Then a basic linked list problem, with multiple approaches and optimisations. Then lambdas and the Stream API.',
  rnd('Round 1 · Projects + DSA + Java', L('✓ current project, in depth', 'deep', 'blue', 76), L('✓ linked list problem', 'linked', 'blue', 76, b=True), L('1 → 2 → 3 → 4 → null', 'list', 'blk', 76), L('many approaches + optimise', 'multiple', 'red', 70), L('✓ Java lambdas', 'lambdas', 'blue', 76), L('✓ Stream API', 'stream', 'blue', 76))),
 ('Round two: a HackerRank test, with two questions. One easy. The other was longest common substring.',
  rnd('Round 2 · HackerRank test', L('Q1. an easy one', 'easy', 'blue', 86), L('Q2. Longest common', 'longest', 'blue', 86, b=True), L('\u00a0'*8+'substring', 'substring', 'blue', 86, b=True), L('\u00a0', 0, 'blk', 24), L('X A [B C D] K', 'substring', 'blk', 100), L('P [B C D] Y Z', 'substring', 'blk', 100))),
 ('Round three: design patterns, Spring Boot, authentication and SQL queries. And why he chose each technology in his projects.',
  rnd('Round 3 · Core Java + design', L('✓ design patterns', 'design', 'blue', 88), L('✓ Spring Boot', 'spring', 'blue', 88), L('✓ authentication', 'authentication', 'blue', 88), L('✓ SQL queries', 'sql', 'blue', 88), L('[“Why this technology?”]', 'why', 'red', 78, b=True))),
 ('Round four: system design. Design something like Shiprocket, focusing on order management and payments.',
  rnd('Round 4 · System design', L('Design a system like', 'something', 'blk', 88), L('Shiprocket', 'shiprocket', 'blk', 150, b=True), L('→ [order management]', 'order', 'blue', 84, b=True), L('→ [payments]', 'payments', 'blue', 84, b=True))),
 ("His fixed pay before this? Eighteen lakhs. That's a thirty percent jump.",
  dict(vis=False, y0=540, h=dict(t='Fixed pay', at=.02, s=74, c='red'), lines=[L('₹18 LPA', 'eighteen', 'blk', 130, b=True), L('→ ₹23.5 LPA', 'lakhs', 'grn', 130, b=True), L('[+30%]', 'thirty', 'red', 200, b=True)])),
 ('Save this before your Paytm interview. Which company should I cover next?',
  dict(vis=False, y0=430, h=dict(t='SAVE THIS', at=.02, s=96, c='red'), lines=[L('R1  projects, linked list,', .15, 'blk', 56, b=True), L('\u00a0\u00a0\u00a0\u00a0\u00a0' 'lambdas, streams', .25, 'blue', 56), L('R2  easy problem +', .4, 'blk', 56, b=True), L('\u00a0\u00a0\u00a0\u00a0\u00a0' 'longest common substring', .5, 'blue', 56), L('R3  design patterns, Spring Boot,', .65, 'blk', 56, b=True), L('\u00a0\u00a0\u00a0\u00a0\u00a0' 'authentication, SQL', .75, 'blue', 56), L('R4  design Shiprocket:', .9, 'blk', 56, b=True), L('\u00a0\u00a0\u00a0\u00a0\u00a0' 'orders + payments', 1.0, 'blue', 56), L('Next company? Comment ↓', 'company', 'red', 62, b=True), L('@' + IG_HANDLE, 'next', 'gry', 46)])),
]
NARRATION, NB = make(S)
NB['top'] = ['PAYTM INTERVIEW', 'SSE · 3+ yrs · Java']
for sc in (NB['scenes'][0], NB['scenes'][-1]): sc['notop'] = True
EP['caption'] = "What Paytm asks in a Senior Software Engineer interview, round by round 👇\nLinked list, longest common substring, Spring Boot, and a Shiprocket-style design.\nBased on one candidate's experience, so your rounds may differ. Save it for your prep.\nWhich company next? Follow @tech.explained.dsa\n\n#interviewexperience #dsa #codinginterview #softwareengineer #paytm #java #systemdesign"
