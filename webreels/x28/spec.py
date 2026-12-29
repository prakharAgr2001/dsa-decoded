from engine.iex import series
# Source: LeetCode Discuss (anonymous), Nykaa SDE1, posted Sep 29 2026. Pasted by the page owner on 2026-12-29. No verdicts or candidate story on purpose.
EP, NARRATION, NB = series("X28", "Nykaa","SDE 1","all 3 rounds","SDE 1 · All rounds",
"Here's what Nykaa asks in an SDE 1 interview. All three rounds.",[
("Round one, DSA. Two questions. First, Course Schedule. Can you finish every course, given the prerequisites?","Round 1 · DSA",["1. [Course Schedule]|course|K","","A → B → C   ✓|finish|b","A → B → A   ✗|prerequisites|r","can you finish them all?|prerequisites|k"]),
("Second, Max Consecutive Ones. You can flip at most K zeros. Find the longest run of ones.","Round 1 · DSA",["2. [Max Consecutive]|max|K","     [Ones III]|ones|K","1 1 0 1 1 0 1|flip|k","flip K = 1 zero|zeros","→ longest run = 5|longest|G"]),
("Round two, low level design. Design Splitwise. Which classes do you need, and how do they interact?","Round 2 · LLD",["Design|design|k","[Splitwise]|splitwise|K","✓ which classes?|classes","✓ how do they interact?|interact"]),
("Round three is called leadership, but it's really system design. Design the complete order flow, starting from the cart.","Round 3 · “Leadership”",["really system design|system|R","","[complete order flow]|complete|K","cart → … → order|cart|b","✓ every stage|cart"]),
("Then the tricky one. Many users try to buy the same item, at the same time. How do you avoid overselling?","Round 3 · Concurrency",["N users → 1 item|users|K","at the same time|item|k","","[avoid overselling]|avoid|R","✓ concurrent updates|overselling"])],
["R1  Course Schedule","     Max Consecutive Ones III","R2  design Splitwise","     classes, interactions","R3  order flow from the cart","     inventory concurrency,","     no overselling"])
EP['caption'] = "What Nykaa asks in an SDE 1 interview, round by round 👇\nCourse Schedule, Splitwise, and N users buying the same item at once.\nBased on one candidate's experience, so your rounds may differ. Save it for your prep.\nWhich company next? Follow @tech.explained.dsa\n\n#interviewexperience #dsa #codinginterview #softwareengineer #nykaa #sde1 #lowleveldesign"
