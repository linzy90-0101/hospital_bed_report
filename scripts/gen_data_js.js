// Generate JS data wrapper files for the standalone HTML report
// Usage: node gen_data_js.js
const fs = require('fs');
const path = require('path');

const demoDir = path.join(__dirname, '..', 'demo');
const outDir = path.join(__dirname, '..', 'frontend', 'data');

if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });

const files = [
  { src: 'today.json', var: 'TODAY_DATA', out: 'today.js' },
  { src: 'mtd_summary.json', var: 'MTD_DATA', out: 'mtd.js' },
  { src: 'departments_table.json', var: 'DEPT_DATA', out: 'dept.js' }
];

files.forEach(f => {
  const srcPath = path.join(demoDir, f.src);
  const outPath = path.join(outDir, f.out);
  if (fs.existsSync(srcPath)) {
    const data = fs.readFileSync(srcPath, 'utf8');
    const content = `// Auto-generated from ${f.src}\nvar ${f.var} = ${data};\n`;
    fs.writeFileSync(outPath, content, 'utf8');
    console.log(`Generated ${outPath} (${(content.length/1024).toFixed(1)}KB)`);
  } else {
    console.warn(`Warning: ${srcPath} not found, skipping`);
  }
});

console.log('Done! Data JS files generated in frontend/data/');