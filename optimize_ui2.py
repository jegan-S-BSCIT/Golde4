import re

def refine_ui_components():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Standardize H2 Section Headers with Premium Glow
    # Currently they are: <h2 class="text-4xl md:text-6xl font-black font-headline tracking-tighter mb-4 text-on-surface"> or similar
    # We will give them a consistent premium look with a slight gradient
    content = re.sub(
        r'<h2 class="text-4xl md:text-5xl font-black font-headline tracking-tighter text-on-surface">(.+?)</h2>',
        r'<h2 class="text-4xl md:text-6xl font-black font-headline tracking-tighter text-transparent bg-clip-text bg-gradient-to-r from-white via-gray-200 to-gray-400 drop-shadow-md pb-2">\1</h2>',
        content
    )
    
    content = re.sub(
        r'<h2 class="text-5xl md:text-6xl font-black font-headline tracking-tighter text-on-surface leading-tight">\s*(.+?)\s*</h2>',
        r'<h2 class="text-4xl md:text-6xl font-black font-headline tracking-tighter text-transparent bg-clip-text bg-gradient-to-r from-white via-gray-200 to-gray-400 drop-shadow-md pb-2">\n                        \1\n                    </h2>',
        content
    )
    
    # "Explore Our Products"
    content = content.replace(
        '<h2 class="text-4xl md:text-6xl font-black font-headline tracking-tighter mb-4 text-on-surface">\n                        Explore Our Products</h2>',
        '<h2 class="text-4xl md:text-6xl font-black font-headline tracking-tighter mb-4 text-transparent bg-clip-text bg-gradient-to-r from-[#F2CA50] via-[#D4AF37] to-[#B38728] drop-shadow-[0_0_15px_rgba(212,175,55,0.4)]">\n                        Explore Our Products</h2>'
    )

    # 2. Add subtle interactive floating to all "Features" grid cards in 'Future of Metals'
    # "group bg-[#0E1628] p-6 lg:p-8 rounded-[16px] border border-[#D4AF37]/20 hover:border-[#D4AF37]/60 hover:shadow-[0_10px_30px_rgba(212,175,55,0.15)] transition-all duration-300 hover:-translate-y-2 flex flex-col gap-4"
    # Make the hover shadow stronger and border fully gold on hover
    content = content.replace(
        'hover:border-[#D4AF37]/60 hover:shadow-[0_10px_30px_rgba(212,175,55,0.15)] transition-all duration-300 hover:-translate-y-2 flex flex-col gap-4',
        'hover:border-[#D4AF37] hover:shadow-[0_15px_40px_rgba(212,175,55,0.3)] transition-all duration-500 hover:-translate-y-3 flex flex-col gap-4'
    )

    # 3. Matrix Table Modernization
    # Desktop Header Row: "hidden md:grid grid-cols-[1.1fr_1fr_1.4fr_0.9fr_1.2fr_1.4fr] gap-4 bg-[#D4AF37] text-black font-bold p-4 lg:px-6 rounded-xl mb-4 shadow-[0_2px_10px_rgba(212,175,55,0.3)]"
    # Let's change background to a sleek premium dark gradient and text to gold, rather than solid gold bg which looks outdated.
    content = content.replace(
        'bg-[#D4AF37] text-black',
        'bg-gradient-to-r from-[#111] to-[#1a1a1a] border border-[#D4AF37]/30 text-[#D4AF37]'
    )
    
    # 4. Global Typography spacing
    content = content.replace('max-w-2xl mx-auto leading-relaxed', 'max-w-3xl mx-auto leading-relaxed text-gray-300')
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    refine_ui_components()
