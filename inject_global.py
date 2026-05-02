import glob
import os

html_files = glob.glob("*.html")
for f_path in html_files:
    with open(f_path, 'r', encoding='utf-8') as f:
        html = f.read()
    
    modified = False
    
    if "assets/css/weighted-interaction.css" not in html:
        html = html.replace('</head>', '    <link rel="stylesheet" href="assets/css/weighted-interaction.css" />\n</head>')
        modified = True
        
    if "assets/js/weighted-interaction.js" not in html:
        html = html.replace('</body>', '    <script src="assets/js/weighted-interaction.js"></script>\n</body>')
        modified = True
        
    if modified:
        with open(f_path, 'w', encoding='utf-8') as f:
            f.write(html)
            print(f"Updated {f_path}")
