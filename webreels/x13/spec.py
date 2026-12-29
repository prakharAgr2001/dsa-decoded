from engine.iespec import *
# Source: interview experience text attached by the page owner on 2026-12-29 (Atlassian SDE 2 Backend, 3 yrs 3 months). No verdicts / candidate story on purpose.
# DSA round was "similar to" LeetCode LCA of a binary tree + LCA IV (many nodes), wrapped in a story. Final offer was still pending in the post.
EP = epd('X13', 'Atlassian SDE 2 interview', 'Interview experience', 'Medium', 'atlassian-sde2', hook='SDE 2 Backend · 3+ years', cover_t=4.0, tail=1.8)
N = '\u00a0'; B_ = N * 5
S = [
 ("Here's what Atlassian asks in an SDE 2 backend interview, for three plus years of experience.",
  dict(vis=False, y0=430, lines=[L('What', .05, 'blk', 160, b=True), L('Atlassian', .15, 'blk', 160, b=True), L('[asks]', .35, 'red', 150, b=True), L('SDE 2 · Backend', 'backend', 'blue', 98), L('3+ years experience', 'three', 'grn', 90, b=True)])),
 ("Six rounds. And in one of them, you're not expected to write the code yourself.",
  dict(vis=False, y0=540, lines=[L('6 rounds', 'six', 'red', 170, b=True), L('and in one of them…', 'one', 'blk', 80), L('[you don’t write]', 'not', 'blue', 100, b=True), L('[the code!]', 'code', 'blue', 110, b=True)])),
 ('Round one, technical screening. Code a logging system. Filter, validate and sort logs. Then design the same service, fast. Database, cache, microservices and load balancers.',
  rnd('Round 1 · Screening · 60 min', L('Code a [logging system]', 'logging', 'blk', 76, b=True), L('✓ filter → validate → sort', 'filter', 'blue', 72), L(N, 0, 'blk', 24), L('Then its system design', 'design', 'red', 76, b=True), L('✓ database, cache', 'database', 'blue', 76), L('✓ microservices', 'microservices', 'blue', 76), L('✓ load balancers', 'load', 'blue', 76))),
 ('Round two, AI low level design. You get a massive codebase, and an AI agent. Prompt it to add new APIs, and to write the tests. The follow-ups? Concurrency, locking and thread safety.',
  rnd('Round 2 · AI + LLD · 60 min', L('massive codebase', 'massive', 'blk', 84, b=True), L('+ [AI agent]', 'agent', 'red', 100, b=True), L('✓ prompt it: add new APIs', 'prompt', 'blue', 72), L('✓ prompt it: write tests', 'tests', 'blue', 72), L('Follow-ups:', 'followups', 'red', 66, b=True), L('concurrency, locking,', 'concurrency', 'blue', 72), L('thread safety', 'thread', 'blue', 72))),
 ('Round three, DSA. Lowest common ancestor of a binary tree. The follow-up? The same thing, for many nodes. And you write the tree class and the tests too.',
  rnd('Round 3 · DSA · 60 min', L('Lowest common ancestor', 'lowest', 'blue', 78, b=True), L(N * 7 + '[3]', 'binary', 'grn', 84, b=True), L(N * 5 + '/' + N * 4 + '\\', 'binary', 'blk', 60), L(N * 4 + '5' + N * 6 + '1', 'binary', 'blk', 84, b=True), L('Follow-up: many nodes', 'many', 'red', 78, b=True), L('✓ write the tree class', 'class', 'blue', 72), L('✓ write the tests', 'tests', 'blue', 72))),
 ('Round four, high level design. Design a Top K system, like the top ten recommended videos. Then, types of load balancers. Layer four, versus layer seven.',
  rnd('Round 4 · HLD · 60 min', L('Design a', 'design#2', 'blk', 84), L('[Top K system]', 'k', 'blk', 124, b=True), L('e.g. top 10 videos', 'ten', 'blue', 80), L(N, 0, 'blk', 24), L('Load balancers:', 'load', 'red', 84, b=True), L('Layer 4 vs Layer 7', 'layer', 'blue', 88, b=True))),
 ('Round five, managerial. Four questions, on leadership, operational excellence, org impact and outcomes.',
  rnd('Round 5 · Managerial · 60 min', L('4 questions', 'four', 'blk', 110, b=True), L('✓ leadership', 'leadership', 'blue', 80), L('✓ operational excellence', 'operational', 'blue', 76), L('✓ org impact', 'org', 'blue', 80), L('✓ outcomes', 'outcomes', 'blue', 80))),
 ("Round six, values. Five questions, on Atlassian's five values. Use the STAR format in both.",
  rnd('Round 6 · Values · 45 min', L('5 questions', 'five', 'blk', 110, b=True), L('on 5 company values', 'values#2', 'blue', 84), L(N, 0, 'blk', 24), L('Answer with [STAR]', 'star', 'red', 90, b=True), L('Situation · Task', 'format', 'blk', 72), L('Action · Result', 'format', 'blk', 72))),
 ('Save this before your Atlassian interview. Which company should I cover next?',
  dict(vis=False, y0=400, h=dict(t='SAVE THIS', at=.02, s=96, c='red'), lines=[
   L('R1  code a logging system', .15, 'blk', 56, b=True), L(B_ + '+ its system design', .25, 'blue', 56), L('R2  AI agent + big codebase', .4, 'blk', 56, b=True), L(B_ + 'concurrency, locking', .5, 'blue', 56),
   L('R3  lowest common ancestor', .65, 'blk', 56, b=True), L('R4  Top K system, L4 vs L7', .8, 'blk', 56, b=True), L('R5  leadership, impact', .95, 'blk', 56, b=True), L('R6  5 company values', 1.1, 'blk', 56, b=True), L('Next company? Comment ↓', 'company', 'red', 62, b=True), L('@' + IG_HANDLE, 'next', 'gry', 46)])),
]
NARRATION, NB = make(S)
NB['top'] = ['ATLASSIAN', 'SDE 2 · Backend · 3+ yrs']
for sc in (NB['scenes'][0], NB['scenes'][-1]): sc['notop'] = True
EP['caption'] = "What Atlassian asks in an SDE 2 Backend interview, round by round 👇\nSix rounds, and in one you prompt an AI agent instead of writing the code yourself.\nBased on one candidate's experience, so your rounds may differ. Save it for your prep.\nWhich company next? Follow @tech.explained.dsa\n\n#interviewexperience #dsa #codinginterview #softwareengineer #atlassian #sde2 #systemdesign"
