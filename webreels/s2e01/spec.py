# Sources (checked 2026-12-28):
# Amazon reports (3, so "asked"):
#   Glassdoor, Amazon SDE Bengaluru (Nov 2025), "Number of Islands (LC 200 - Medium)"
#     https://static.glassdoor.sg/Interview/Amazon-Software-Development-Engineer-SDE-Interview-Questions-EI_IE6036.0,6_KO7,40.htm
#   Taro, Amazon SWE II, Ireland Indiana (3 Nov 2025), grid of land and water
#     https://www.jointaro.com/interviews/companies/amazon/experiences/software-engineer-swe-ii-ireland-indiana-november-3-2025-no-offer-neutral-dcc77aaf/
#   Taro, Amazon SWE, Sunnyvale (15 Apr 2025), tech screen on Number of Islands
#     https://www.jointaro.com/interviews/companies/amazon/experiences/software-engineer-sunnyvale-ca-april-15-2025-accepted-offer-positive-17f6da45/
# Salary: AmbitionBox Amazon SDE-2 India, Rs 39.5 L - 70 L (based on 300+ salaries, updated 2025) -> hook "40 lakh"
# Numbers checked with node: grid below -> 4 islands, 9 land cells. 1,000 x 1,000 map = 10^12 pair checks.
EP = dict(id='S2E01', short='Number of Islands', title='Number of Islands', pattern='Flood fill', difficulty='Medium',
          official='https://leetcode.com/problems/number-of-islands/', company='Amazon', claim='asked', year=2025, lpa=40, role='SDE-2',
          hook='sink the whole island', cover_t=24.0, tail=0.8, bpm=108, drop_scenes=(4,), music_gain=.7, duck=.45)
NARRATION = [
    'Want a 40 lakh job at Amazon? This exact question keeps showing up in their interviews.',
    'Here is a grid. Ones are land, zeros are water. How many islands are there?',
    'Four islands. Each one is a group of ones joined up, down, left or right.',
    'Brute force: compare every land cell with every other one. On a thousand by thousand map, that is a trillion checks. Rejected.',
    'The trick: scan the grid. When you hit land you have not counted, add one island, then flood fill it.',
    'Top left is land. Count one. The flood fill turns the whole island to water, so it is never counted again.',
    'Next land: row one, column three. Count two. Then row two, column two: three. Then row three: four.',
    'Total: four islands. Each cell is visited once. O of rows times columns.',
    "Comment NOTES, and I'll send you five more questions with this exact pattern.",
]
