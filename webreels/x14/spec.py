from engine.iespec import *
# Source: LeetCode Discuss post (anonymous) attached by the page owner on 2026-12-29: Kotak SDE 2 Backend, India, Aug 2026, posted Sep 17 2026. Verdict left out on purpose.
EP = epd('X14', 'Kotak SDE 2 interview', 'Interview experience', 'Medium', 'kotak-sde2', hook='SDE 2 Backend · 3+ years', cover_t=4.0, tail=1.8)
N = '\u00a0'; B_ = N * 5
S = [
 ("Here's what Kotak asks in an SDE 2 backend interview, for three plus years of experience.",
  dict(vis=False, y0=430, lines=[L('What Kotak', .05, 'blk', 160, b=True), L('[asks]', .3, 'red', 160, b=True), L('SDE 2 · Backend', 'backend', 'blue', 98), L('3+ years experience', 'three', 'grn', 90, b=True)])),
 ('Round one is ninety minutes, with three parts. First, DSA. Valid parentheses, and valid palindrome.',
  rnd('Round 1 · 90 min', L('DSA + LLD + HLD', 'three', 'blk', 100, b=True), L(N, 0, 'blk', 24), L('DSA · 30 min', 'dsa', 'red', 80, b=True), L('✓ valid parentheses', 'parentheses', 'blue', 80), L(B_ + '( { } )', 'parentheses', 'blk', 80), L('✓ valid palindrome', 'palindrome', 'blue', 80))),
 ('Then, low level design. A food delivery app, like Zomato. Entities, class diagram, design patterns, SOLID and OOP. No machine coding.',
  rnd('Round 1 · LLD · 45 min', L('Design a', 'food', 'blk', 80), L('[food delivery app]', 'food', 'blk', 98, b=True), L('✓ entities', 'entities', 'blue', 76), L('✓ class diagram', 'class', 'blue', 76), L('✓ design patterns', 'patterns', 'blue', 76), L('✓ SOLID + OOP', 'solid', 'blue', 76), L('no machine coding', 'machine', 'red', 76, b=True))),
 ('Then five quick system design questions. Network partitions. Types of locks. Consistency versus availability. Strong versus eventual consistency. And idempotency keys, for placing an order.',
  rnd('Round 1 · HLD · 15 min', L('5 quick questions', 'five', 'blk', 96, b=True), L('1. network partition', 'network', 'blue', 76), L('2. types of locks', 'locks', 'blue', 76), L('3. consistency vs availability', 'consistency', 'blue', 66), L('4. strong vs eventual', 'strong', 'blue', 76), L('5. [idempotency key]', 'idempotency', 'red', 80, b=True))),
 ('Round two. One behavioural question, on an ambiguous project. Then two DSA problems, in forty-five minutes. Coin change. And a hard one, largest rectangle in a histogram.',
  rnd('Round 2 · 60 min', L('✓ “an ambiguous project?”', 'ambiguous', 'blue', 72), L(N, 0, 'blk', 20), L('DSA · 45 min', 'dsa', 'red', 84, b=True), L('✓ coin change', 'coin', 'blue', 84, b=True), L(B_ + 'medium · DP', 'coin', 'blk', 66), L('✓ [largest rectangle]', 'largest', 'blue', 84, b=True), L(B_ + 'in a histogram · hard', 'histogram', 'blk', 66))),
 ('Round three, the hiring manager. Design an app to book a vehicle, and process its loan. Entities, class diagram, and a high level diagram in five minutes.',
  rnd('Round 3 · Hiring manager · 60 min', L('Design an app:', 'design', 'blk', 80), L('[book a vehicle]', 'book', 'blk', 100, b=True), L('[+ process the loan]', 'process', 'blk', 90, b=True), L('✓ entities', 'entities', 'blue', 78), L('✓ class diagram', 'class', 'blue', 78), L('✓ HLD in 5 minutes', 'five', 'red', 84, b=True))),
 ('Then the follow-ups. Failures, bottlenecks and scaling. Queues, caches and load balancers. And patterns. Strategy, Singleton, Factory and Decorator.',
  rnd('Round 3 · Follow-ups', L('✓ failures, bottlenecks', 'failures', 'blue', 78), L('✓ scaling', 'scaling', 'blue', 78), L('✓ queues, caches, LBs', 'queues', 'blue', 78), L(N, 0, 'blk', 20), L('Which pattern fits?', 'patterns', 'red', 84, b=True), L('Strategy · Singleton', 'strategy', 'blk', 80), L('Factory · Decorator', 'factory', 'blk', 80))),
 ('Save this before your Kotak interview. Which company should I cover next?',
  dict(vis=False, y0=400, h=dict(t='SAVE THIS', at=.02, s=96, c='red'), lines=[
   L('R1  valid parentheses, palindrome', .15, 'blk', 54, b=True), L(B_ + 'LLD: food delivery app', .3, 'blue', 54), L(B_ + 'locks, consistency, idempotency', .4, 'blue', 54), L('R2  coin change,', .55, 'blk', 54, b=True), L(B_ + 'largest rectangle in histogram', .65, 'blue', 54),
   L('R3  vehicle booking + loan app', .8, 'blk', 54, b=True), L(B_ + 'LLD + HLD, design patterns', .9, 'blue', 54), L('Next company? Comment ↓', 'company', 'red', 62, b=True), L('@' + IG_HANDLE, 'next', 'gry', 46)])),
]
NARRATION, NB = make(S)
NB['top'] = ['KOTAK', 'SDE 2 · Backend · 3+ yrs']
for sc in (NB['scenes'][0], NB['scenes'][-1]): sc['notop'] = True
EP['caption'] = "What Kotak asks in an SDE 2 Backend interview, round by round 👇\nDSA + LLD + HLD in a single 90-minute round.\nBased on one candidate's experience, so your rounds may differ. Save it for your prep.\nWhich company next? Follow @tech.explained.dsa\n\n#interviewexperience #dsa #codinginterview #softwareengineer #kotak #sde2 #lowleveldesign"
