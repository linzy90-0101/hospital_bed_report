import os

filepath = os.path.join(os.path.dirname(__file__), '..', 'frontend', 'today-standalone.html')
filepath = os.path.abspath(filepath)

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

old = "v>=97?'#ff6b6b':v>=95?'#f39c12':'#2ecc71'"
new = "v>=97?'#EF4444':v>=95?'#F59E0B':'#10B981'"

if old in content:
    content = content.replace(old, new)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print('Colors updated successfully')
else:
    print('Pattern not found - may already be updated')
    # Check if already updated
    if new in content:
        print('Already updated to new colors')
    else:
        print('ERROR: Neither old nor new pattern found')