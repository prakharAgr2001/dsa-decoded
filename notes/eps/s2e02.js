// Trapping Rain Water: two pointers. Plain JavaScript, run with node.
function trap(height) {
  let left = 0, right = height.length - 1;
  let leftMax = 0, rightMax = 0, water = 0;
  while (left < right) {
    if (height[left] < height[right]) {
      // left side is the shorter wall, so its water is already decided
      leftMax = Math.max(leftMax, height[left]);
      water += leftMax - height[left];
      left++;
    } else {
      rightMax = Math.max(rightMax, height[right]);
      water += rightMax - height[right];
      right--;
    }
  }
  return water;
}

// Tests, including edge cases
const tests = [
  ['example', [2, 0, 4, 1, 0, 3], 7],
  ['no walls, no water', [1, 2, 3, 4], 0],
  ['bowl', [3, 0, 0, 2], 4],
  ['single bar', [5], 0],
  ['empty', [], 0],
  ['flat', [2, 2, 2], 0],
];
for (const [name, h, expected] of tests) {
  const got = trap(h);
  console.log(`${got === expected ? 'PASS' : 'FAIL'} ${name}: got ${got}, expected ${expected}`);
}
