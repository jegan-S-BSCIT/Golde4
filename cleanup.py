import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Remove inline applyWeightedInteraction function block
html = re.sub(r'// 3\. Premium Weighted Interactive Engine.*?interactiveContainers\.forEach\(applyWeightedInteraction\);', '// Premium Weighted Interactive Engine is now externalized', html, flags=re.DOTALL)

# Add script tag if not present
if 'assets/js/weighted-interaction.js' not in html:
    html = html.replace('</body>', '<script src="assets/js/weighted-interaction.js"></script>\n</body>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
