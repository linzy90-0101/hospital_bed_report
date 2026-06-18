const fs = require('fs');
const path = require('path');

const filepath = path.join(__dirname, '..', 'frontend', 'today-standalone.html');
let content = fs.readFileSync(filepath, 'utf8');

const oldPattern = "v>=97?'#ff6b6b':v>=95?'#f39c12':'#2ecc71'";
const newPattern = "v>=97?'#EF4444':v>=95?'#F59E0B':'#10B981'";

if (content.includes(oldPattern)) {
  content = content.replace(oldPattern, newPattern);
  fs.writeFileSync(filepath, content, 'utf8');
  console.log('Colors updated successfully');
} else if (content.includes(newPattern)) {
  console.log('Already updated to new colors');
} else {
  console.log('ERROR: Pattern not found');
}