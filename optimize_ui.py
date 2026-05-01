import re

def optimize_ui():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # --- HERO SECTION ---
    # 1. Headline size adjustment (better mobile scaling)
    content = content.replace(
        'text-6xl md:text-7xl lg:text-[6rem]',
        'text-5xl md:text-7xl lg:text-[6rem]'
    )
    
    # 2. Hero buttons: full width on mobile, better spacing
    # Explore Button
    content = content.replace(
        'w-full sm:w-auto">',
        'w-full sm:w-auto justify-center">'
    )
    # Start SIP secondary button
    content = content.replace(
        'bg-[#111]/40 border border-[#D4AF37]/30 backdrop-blur-md text-white',
        'bg-transparent border-2 border-[#D4AF37] text-[#D4AF37] font-semibold backdrop-blur-sm shadow-[0_0_15px_rgba(212,175,55,0.1)]'
    )
    
    # --- PRODUCT CARDS ---
    # To fix "Add consistent padding and spacing, readable text inside cards, buttons full width"
    # The current structure has image and text in separate flex containers (grid-cols-2).
    # We will adjust Typography and Spacing for the text blocks.
    
    # Target product content containers
    content = content.replace(
        'class="space-y-6 flex flex-col justify-center"',
        'class="space-y-5 flex flex-col justify-center p-4 md:p-8 bg-[#111]/30 rounded-2xl border border-white/5 backdrop-blur-md shadow-lg"'
    )
    content = content.replace(
        'class="space-y-6 md:pr-8 order-2 md:order-1"',
        'class="space-y-5 md:pr-8 order-2 md:order-1 p-4 md:p-8 bg-[#111]/30 rounded-2xl border border-white/5 backdrop-blur-md shadow-lg"'
    )
    content = content.replace(
        'class="space-y-6 md:pl-8"',
        'class="space-y-5 md:pl-8 p-4 md:p-8 bg-[#111]/30 rounded-2xl border border-white/5 backdrop-blur-md shadow-lg"'
    )

    # Ensure all product text uses better hierarchy
    content = re.sub(
        r'<h3 class="text-4xl font-headline font-bold text-on-surface">(.+?)</h3>',
        r'<h3 class="text-3xl md:text-4xl font-headline font-bold text-white tracking-tight">\1</h3>',
        content
    )
    
    content = re.sub(
        r'<p class="text-on-surface-variant text-lg font-light leading-relaxed">(.+?)</p>',
        r'<p class="text-gray-300 text-base md:text-lg font-light leading-relaxed">\1</p>',
        content
    )

    # Button uniformity: Product buttons should be w-full on mobile, auto on desktop
    # "inline-flex items-center w-max gap-3 text-[#111] bg-gradient-to-r from-[#F2CA50] to-[#B38728] px-8 py-4 rounded-xl font-headline font-bold text-lg hover:brightness-110 hover:shadow-[0_0_25px_rgba(212,175,55,0.4)] transition-all duration-300 group/btn"
    content = content.replace('w-max gap-3', 'w-full md:w-max justify-center gap-3')
    
    # Other product buttons lack w-max but we make them uniform
    # "inline-flex items-center gap-3 text-[#111] bg-[#D4AF37] px-8 py-4 rounded-xl font-headline font-bold text-lg hover:brightness-110 hover:scale-105 transition-all shadow-[0_0_20px_rgba(212,175,55,0.3)]"
    content = content.replace(
        'inline-flex items-center gap-3 text-[#111] bg-[#D4AF37]',
        'inline-flex items-center justify-center w-full md:w-max gap-3 text-[#111] bg-[#D4AF37]'
    )
    
    # 4. Global vertical spacing
    # "space-y-24 md:space-y-32" -> Give consistent breathing room
    content = content.replace('space-y-24 md:space-y-32', 'space-y-20 md:space-y-32')
    
    # Hero container tweaks
    content = content.replace('mb-10 drop-shadow-lg', 'mb-12 mt-4 drop-shadow-lg')

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    optimize_ui()
