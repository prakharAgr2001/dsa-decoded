from engine.iespec import *
# Source: Avathon SDE 2 interview experience pasted by the page owner on 2026-12-29 (3 yrs 3 months). Verdicts, hold and withdrawal left out on purpose.
EP = epd('X15', 'Avathon SDE 2 interview', 'Interview experience', 'Medium', 'avathon-sde2', hook='SDE 2 · 3+ years · all rounds', cover_t=4.0, tail=1.8)
N = '\u00a0'; B_ = N * 5
S = [
 ("Here's what Avathon asks in an SDE 2 interview, for three plus years of experience.",
  dict(vis=False, y0=430, lines=[L('What Avathon', .05, 'blk', 140, b=True), L('[asks]', .3, 'red', 160, b=True), L('SDE 2', 'sde', 'blue', 110), L('3+ years experience', 'three', 'grn', 90, b=True)])),
 ('Round one, DSA. Thirty minutes, one question. Three Sum. Find three numbers that add up to zero.',
  rnd('Round 1 · DSA · 30 min', L('1 question', 'one#2', 'blk', 90, b=True), L('[3Sum]', 'sum', 'red', 170, b=True), L('[-1] 0 [-1] 4 [2]', 'find', 'blk', 100), L('three numbers → sum 0', 'numbers', 'blue', 80))),
 ('Round two is called high level design, but it covers almost everything. Starting with .NET. The CLR, garbage collection, abstract classes, and .NET Core versus Framework.',
  rnd('Round 2 · “HLD” · 45 min', L('[asks everything]', 'everything', 'red', 100, b=True), L('First, .NET', 'net', 'blk', 90, b=True), L('✓ the CLR', 'clr', 'blue', 78), L('✓ garbage collection', 'garbage', 'blue', 78), L('✓ abstract class', 'abstract', 'blue', 78), L('✓ .NET Core vs Framework', 'core', 'blue', 74))),
 ('Then system design. Monolith versus microservices. RabbitMQ versus Kafka. ZooKeeper. And distributed locking.',
  rnd('Round 2 · System design', L('Monolith vs', 'monolith', 'blk', 88, b=True), L(B_ + 'microservices', 'microservices', 'blue', 88, b=True), L('RabbitMQ vs [Kafka]', 'rabbitmq', 'blk', 88, b=True), L('✓ ZooKeeper', 'zookeeper', 'blue', 84), L('✓ distributed locking', 'distributed', 'blue', 84))),
 ('Then data. What is Redis, and when should you cache? What is a Bloom filter? And a SQL query, for the second highest salary.',
  rnd('Round 2 · Caching + databases', L('✓ what is Redis?', 'redis', 'blue', 84), L('✓ when to cache?', 'cache', 'blue', 84), L('✓ [Bloom filter]', 'bloom', 'red', 92, b=True), L(N, 0, 'blk', 24), L('SQL query:', 'sql', 'blk', 84, b=True), L('2nd highest salary', 'second', 'blue', 90, b=True))),
 ('Then security and frontend. Authentication versus authorization. JWT versus OAuth. React, the virtual DOM, Redux, and promises.',
  rnd('Round 2 · Security + frontend', L('authentication vs', 'authentication', 'blk', 80, b=True), L(B_ + 'authorization', 'authorization', 'blue', 80, b=True), L('JWT vs OAuth 2.0', 'jwt', 'blk', 84, b=True), L(N, 0, 'blk', 24), L('✓ React, [virtual DOM]', 'react', 'blue', 80), L('✓ Redux', 'redux', 'blue', 80), L('✓ promises', 'promises', 'blue', 80))),
 ('Round three, the hiring manager. Past projects and tech stack. Docker versus Kubernetes. SQL versus NoSQL. And after that, a final behavioural round.',
  rnd('Round 3 · Hiring manager · 45 min', L('✓ past projects', 'projects', 'blue', 82), L('✓ tech stack', 'tech', 'blue', 82), L('Docker vs Kubernetes', 'docker', 'blk', 82, b=True), L('SQL vs NoSQL', 'sql', 'blk', 82, b=True), L(N, 0, 'blk', 24), L('[+ behavioural round]', 'final', 'red', 82, b=True))),
 ('Save this before your Avathon interview. Which company should I cover next?',
  dict(vis=False, y0=400, h=dict(t='SAVE THIS', at=.02, s=96, c='red'), lines=[
   L('R1  3Sum', .15, 'blk', 54, b=True), L('R2  .NET: CLR, garbage collection', .3, 'blk', 54, b=True), L(B_ + 'Kafka, ZooKeeper, locking', .4, 'blue', 54), L(B_ + 'Redis, Bloom filter, SQL', .5, 'blue', 54), L(B_ + 'JWT vs OAuth', .6, 'blue', 54), L(B_ + 'React, virtual DOM, Redux', .7, 'blue', 54),
   L('R3  projects, Docker vs Kubernetes', .85, 'blk', 54, b=True), L('R4  behavioural', 1.0, 'blk', 54, b=True), L('Next company? Comment ↓', 'company', 'red', 62, b=True), L('@' + IG_HANDLE, 'next', 'gry', 46)])),
]
NARRATION, NB = make(S)
NB['top'] = ['AVATHON', 'SDE 2 · 3+ yrs']
for sc in (NB['scenes'][0], NB['scenes'][-1]): sc['notop'] = True
EP['caption'] = 'What Avathon asks in an SDE 2 interview, round by round 👇\nOne "HLD" round that covers .NET, Kafka, Redis, JWT and React.\nBased on one candidate\'s experience, so your rounds may differ. Save it for your prep.\nWhich company next? Follow @tech.explained.dsa\n\n#interviewexperience #dsa #codinginterview #softwareengineer #avathon #sde2 #dotnet'
