// Number of Islands: flood fill. Plain JavaScript, run with node.
function numIslands(grid) {
  if (!grid || grid.length === 0) return 0;
  const rows = grid.length, cols = grid[0].length;
  const g = grid.map(row => row.slice()); // copy, so the input is not changed
  const sink = (r, c) => {
    if (r < 0 || c < 0 || r >= rows || c >= cols || g[r][c] !== 1) return;
    g[r][c] = 0; // mark as visited by turning it to water
    sink(r + 1, c); sink(r - 1, c); sink(r, c + 1); sink(r, c - 1);
  };
  let count = 0;
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < cols; c++) {
      if (g[r][c] === 1) { count++; sink(r, c); }
    }
  }
  return count;
}

// Tests, including edge cases
const tests = [
  ['example grid', [[1,1,0,0,0],[1,1,0,1,1],[0,0,1,0,0],[0,0,0,1,1]], 4],
  ['all water', [[0,0],[0,0]], 0],
  ['all land (one island)', [[1,1],[1,1]], 1],
  ['single land cell', [[1]], 1],
  ['empty grid', [], 0],
  ['diagonal cells are separate', [[1,0],[0,1]], 2],
];
for (const [name, grid, expected] of tests) {
  const got = numIslands(grid);
  console.log(`${got === expected ? 'PASS' : 'FAIL'} ${name}: got ${got}, expected ${expected}`);
}
