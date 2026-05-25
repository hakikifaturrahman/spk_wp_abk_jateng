import os

filepath = 'templates/index.html'
with open(filepath, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Extract from line 242 up to the end of main content (around 412)
content_start = 0
for i, line in enumerate(lines):
    if '<!-- Header Section -->' in line:
        content_start = i
        break

content_end = 0
for i, line in enumerate(lines):
    if '<!-- Contextual FAB -->' in line:
        content_end = i
        break

main_content = lines[content_start:content_end]

script_start = 0
for i, line in enumerate(lines):
    if '<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>' in line:
        script_start = i
        break

script_content = lines[script_start:]
# Remove </body> and </html>
script_content = [l for l in script_content if '</body>' not in l and '</html>' not in l]

new_lines = [
    '{% extends "base.html" %}\n',
    '{% block title %}Dashboard{% endblock %}\n\n',
    '{% block extra_head %}\n',
    '<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />\n',
    '{% endblock %}\n\n',
    '{% block extra_css %}\n',
    '/* Marker Styles */\n',
    '.custom-marker { background: transparent; text-align: center; }\n',
    '.marker-box { display: inline-block; padding: 6px 12px 18px 12px; border-radius: 12px; border: 2px solid; background-color: rgba(30, 32, 36, 0.85); backdrop-filter: blur(4px); color: white; font-size: 11px; font-weight: 600; position: relative; min-width: 60px; }\n',
    '.marker-icon { font-size: 20px; margin-bottom: 3px; }\n',
    '.marker-pill { position: absolute; bottom: -10px; left: 50%; transform: translateX(-50%); border: 1px solid; border-radius: 20px; padding: 3px 10px; font-size: 10px; font-weight: 700; white-space: nowrap; background-color: #282a2e; color: white; text-transform: uppercase; }\n',
    '.leaflet-popup-content-wrapper { background: #282a2e; color: white; border-radius: 8px; border: 1px solid #333539; }\n',
    '.leaflet-popup-tip { background: #282a2e; }\n',
    '#map { z-index: 1; }\n',
    '{% endblock %}\n\n',
    '{% block content %}\n'
]

new_lines.extend(main_content)
new_lines.append('{% endblock %}\n\n')
new_lines.append('{% block extra_scripts %}\n')
new_lines.extend(script_content)
new_lines.append('{% endblock %}\n')

with open(filepath, 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Done refactoring templates/index.html")
