from engine.iespec import *
# Source: interview experience text pasted by the page owner on 2026-12-29 (Wells Fargo, Software Engineer - Java, 2.1 yrs, 2026). No URL and no salary given.
# The post says RestControllerAdvice = ControllerAdvice + RequestBody; it is actually + ResponseBody, so the expansion is not shown.
EP = epd('X12', 'Wells Fargo Java interview', 'Interview experience', 'Medium', 'wells-fargo-java', hook='Java · 2+ years · all rounds', cover_t=4.0, tail=1.8)
B_ = '\u00a0' * 5
S = [
 ("Here's what Wells Fargo asked a Java engineer with two plus years of experience.",
  dict(vis=False, y0=430, lines=[L('What Wells', .05, 'blk', 160, b=True), L('Fargo [asked]', .3, 'red', 150, b=True), L('Software Engineer · Java', 'java', 'blue', 76), L('2+ years experience', 'two', 'grn', 90, b=True)])),
 ('First, a HackerRank test. One coding question and four MCQs. Then, three rounds.',
  rnd('Online test · HackerRank', L('1 coding question', 'coding', 'blue', 92), L('4 MCQs', 'four', 'blue', 92), L('\u00a0', 0, 'blk', 30), L('then 3 rounds', 'three', 'red', 120, b=True))),
 ('Round one was technical, and it was the big one. Current project architecture, and personal projects, in depth. Then Java. Functional interfaces, immutable classes, exception handling, and a coding problem using the Stream API.',
  rnd('Round 1 · Projects + Java', L('✓ project architecture', 'architecture', 'blue', 76), L('✓ personal projects', 'personal', 'blue', 76), L('✓ functional interfaces', 'functional', 'blue', 76), L('✓ immutable class', 'immutable', 'blue', 76), L('✓ exception handling', 'exception', 'blue', 76), L('[code: a Stream API query]', 'coding', 'red', 70, b=True))),
 ('Then Spring and microservices. The Transactional annotation, Rest Controller Advice, lazy versus eager loading, and circuit breakers. And what if a downstream app is not available?',
  rnd('Round 1 · Spring + microservices', L('✓ @Transactional', 'transactional', 'blue', 76), L('✓ @RestControllerAdvice', 'rest', 'blue', 76), L('✓ lazy vs eager loading', 'lazy', 'blue', 76), L('✓ circuit breaker', 'circuit', 'blue', 76, b=True), L('service A → ✗ service B', 'downstream', 'blk', 74), L('[“Downstream app is down?”]', 'downstream', 'red', 68, b=True))),
 ('Then the surprise. Types of embeddings, and vector databases. In a Java interview. Plus CI/CD, and a real production issue.',
  rnd('Round 1 · The surprise', L('[embeddings]', 'embeddings', 'red', 124, b=True), L('[vector DB]', 'vector', 'red', 124, b=True), L('in a Java interview!', 'java', 'blk', 80), L('✓ CI/CD', 'cicd', 'blue', 80), L('✓ a production issue', 'production', 'blue', 80))),
 ('Round two, the hiring manager. Projects again, in depth. Day to day work, production issues, CI/CD, scenario and behavioural questions, and basic React.',
  rnd('Round 2 · Hiring manager', L('✓ projects, in depth', 'projects', 'blue', 78, b=True), L('✓ day-to-day work', 'day', 'blue', 78), L('✓ production issues, CI/CD', 'production', 'blue', 74), L('✓ scenario questions', 'scenario', 'blue', 78), L('✓ behavioural questions', 'behavioural', 'blue', 78), L('[✓ basic React]', 'react', 'red', 80, b=True))),
 ('Round three, HR. Notice period and salary negotiation.',
  rnd('Round 3 · HR', L('✓ notice period', 'notice', 'blue', 96), L('✓ salary negotiation', 'salary', 'blue', 88))),
 ('Save this before your Wells Fargo interview. Which company should I cover next?',
  dict(vis=False, y0=400, h=dict(t='SAVE THIS', at=.02, s=96, c='red'), lines=[
   L('OA  1 coding + 4 MCQs', .15, 'blk', 54, b=True), L('R1  projects, Streams, Java basics,', .3, 'blk', 54, b=True), L(B_ + '@Transactional, circuit breaker,', .4, 'blue', 54), L(B_ + 'lazy/eager, CI/CD,', .5, 'blue', 54), L(B_ + 'embeddings, vector DB', .6, 'blue', 54),
   L('R2  projects, production issues,', .75, 'blk', 54, b=True), L(B_ + 'behavioural, basic React', .85, 'blue', 54), L('R3  notice period, salary', 1.0, 'blk', 54, b=True), L('Next company? Comment ↓', 'company', 'red', 62, b=True), L('@' + IG_HANDLE, 'next', 'gry', 46)])),
]
NARRATION, NB = make(S)
NB['top'] = ['WELLS FARGO', 'Software Engineer · Java · 2+ yrs']
for sc in (NB['scenes'][0], NB['scenes'][-1]): sc['notop'] = True
EP['caption'] = "What Wells Fargo asks in a Java Software Engineer interview, round by round 👇\nStreams, circuit breakers, and a surprise: embeddings and vector databases.\nBased on one candidate's experience, so your rounds may differ. Save it for your prep.\nWhich company next? Follow @tech.explained.dsa\n\n#interviewexperience #dsa #codinginterview #softwareengineer #wellsfargo #java #springboot"
