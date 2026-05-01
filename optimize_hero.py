import re

def refine_hero():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # We want to replace the entire <section class="hero-section ..."> to the closing </section>
    # To do this safely, we will locate the hero content
    
    # 1. Update Video Background for left-to-right fade & slight blur
    content = content.replace(
        '<video autoplay loop muted playsinline class="absolute inset-0 w-full h-full object-cover pointer-events-none mix-blend-screen opacity-[0.85] scale-[1.1] translate-y-[3%] -translate-x-[2%]" style="z-index: 0;">',
        '<video autoplay loop muted playsinline class="absolute inset-0 w-full h-full object-cover pointer-events-none opacity-60 mix-blend-screen scale-[1.05] translate-x-[5%] blur-[2px]" style="z-index: 0;">'
    )

    # 2. Add Left-to-Right Dark Gradient for readability
    if 'bg-gradient-to-r from-[#0B0B0B]' not in content:
        content = content.replace(
            '<!-- Bottom Fade (Blends seamlessly into the black background below) -->',
            '<!-- Left-to-Right Reading Gradient -->\n                <div class="absolute inset-0 w-full md:w-[70%] bg-gradient-to-r from-[#0B0B0B] via-[#0B0B0B]/90 to-transparent z-10 pointer-events-none"></div>\n                <!-- Bottom Fade (Blends seamlessly into the black background below) -->'
        )
        
    # 3. Add explicit w-1/2 or max-w structure to the Left Content container for perfect grid alignment
    content = content.replace(
        '<div class="flex flex-col items-start text-left z-30 relative">',
        '<div class="flex flex-col items-start text-left z-30 relative w-full md:w-[55%] lg:w-[50%]">'
    )
    
    # 4. Enhance Badge
    content = content.replace(
        'class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-[#D4AF37]/10 border border-[#D4AF37]/30 backdrop-blur-md mb-6 opacity-0"',
        'class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-gradient-to-r from-[#D4AF37]/10 to-transparent border border-[#D4AF37]/20 backdrop-blur-sm mb-6 opacity-0"'
    )
    
    # 5. Perfect Headline Typography
    content = content.replace(
        'text-5xl md:text-7xl lg:text-[6rem] mb-6 text-white drop-shadow-[0_0_20px_rgba(0,0,0,0.8)]',
        'text-5xl md:text-7xl lg:text-[5.5rem] mb-6 text-white drop-shadow-[0_4px_20px_rgba(0,0,0,0.6)] leading-[1.1] tracking-[-0.02em]'
    )
    
    # 6. Smooth Tagline Enhancements
    content = content.replace(
        '<p class="text-[#E7DFBA]/90 text-xl md:text-2xl font-body font-light max-w-lg mb-12 mt-4 drop-shadow-lg opacity-0 leading-relaxed"',
        '<p class="text-white/70 text-lg md:text-xl lg:text-[22px] font-body font-light max-w-[90%] md:max-w-md mb-12 mt-2 opacity-0 leading-relaxed tracking-wide"'
    )
    
    # 7. Button Redesign (Spacing and UI)
    content = content.replace(
        'gap-4 opacity-0 w-full sm:w-auto',
        'gap-4 sm:gap-6 opacity-0 w-full sm:w-auto'
    )
    
    # 8. Primary Button UI
    content = content.replace(
        'bg-gradient-to-r from-[#D4AF37] to-[#B38728] text-[#050505] px-8 py-4 rounded-xl font-headline font-bold text-lg hover:scale-[1.03] hover:shadow-[0_0_30px_rgba(212,175,55,0.5)] transition-all duration-300 overflow-hidden w-full sm:w-auto justify-center',
        'bg-gradient-to-r from-[#D4AF37] to-[#B38728] text-[#0B0B0B] px-8 sm:px-10 py-3.5 sm:py-4 rounded-xl font-headline font-bold text-base sm:text-lg shadow-[0_8px_20px_rgba(212,175,55,0.25)] hover:shadow-[0_10px_30px_rgba(212,175,55,0.4)] hover:-translate-y-1 transition-all duration-300 overflow-hidden w-full sm:w-auto justify-center'
    )
    
    # 9. Secondary Button UI
    content = content.replace(
        'bg-transparent border-2 border-[#D4AF37] text-[#D4AF37] font-semibold backdrop-blur-sm shadow-[0_0_15px_rgba(212,175,55,0.1)] px-8 py-4 rounded-xl font-headline font-medium text-lg hover:bg-white/10 hover:border-[#D4AF37]/60 transition-all duration-300 w-full sm:w-auto justify-center',
        'bg-transparent border border-[#D4AF37]/80 text-[#D4AF37] hover:bg-[#D4AF37] hover:text-[#0B0B0B] backdrop-blur-sm px-8 sm:px-10 py-3.5 sm:py-4 rounded-xl font-headline font-semibold text-base sm:text-lg transition-all duration-300 hover:-translate-y-1 shadow-none w-full sm:w-auto justify-center'
    )

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
        
    print("Hero UI Refined Perfectly!")

if __name__ == "__main__":
    refine_hero()
