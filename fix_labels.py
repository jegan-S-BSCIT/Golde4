import re

def fix_bar_chart():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # Define the correctly structured premium UI bar chart
    chart_html = """                        <div class="flex items-end justify-between min-w-[800px] h-[350px] md:h-[450px] gap-2 md:gap-4 mt-8 px-4 border-b border-white/10 relative">
                        
                            <!-- 1925 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-lg bar-fill opacity-40 relative flex justify-center" style="height: 5%; animation: barRise 1s ease-out forwards;">
                                   <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-[#D4AF37]/70 font-semibold text-[10px] md:text-sm tracking-widest whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 1s forwards;">~₹18</span>
                                </div>
                                <span class="text-white/40 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1925</span>
                            </div>

                            <!-- 1935 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-lg bar-fill opacity-40 relative flex justify-center" style="height: 6%; animation: barRise 1s ease-out 0.1s forwards;">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-[#D4AF37]/70 font-semibold text-[10px] md:text-sm tracking-widest whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 1.1s forwards;">~₹32</span>
                                </div>
                                <span class="text-white/40 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1935</span>
                            </div>

                            <!-- 1945 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-lg bar-fill opacity-40 relative flex justify-center" style="height: 8%; animation: barRise 1s ease-out 0.2s forwards;">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-[#D4AF37]/70 font-semibold text-[10px] md:text-sm tracking-widest whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 1.2s forwards;">~₹88</span>
                                </div>
                                <span class="text-white/40 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1945</span>
                            </div>

                            <!-- 1955 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-lg bar-fill opacity-40 relative flex justify-center" style="height: 7%; animation: barRise 1s ease-out 0.3s forwards;">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-[#D4AF37]/70 font-semibold text-[10px] md:text-sm tracking-widest whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 1.3s forwards;">~₹63</span>
                                </div>
                                <span class="text-white/40 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1955</span>
                            </div>

                            <!-- 1965 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-lg bar-fill opacity-40 relative flex justify-center" style="height: 8%; animation: barRise 1s ease-out 0.4s forwards;">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-[#D4AF37]/70 font-semibold text-[10px] md:text-sm tracking-widest whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 1.4s forwards;">~₹71</span>
                                </div>
                                <span class="text-white/40 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1965</span>
                            </div>

                            <!-- 1970 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-lg bar-fill opacity-50 relative flex justify-center" style="height: 10%; animation: barRise 1s ease-out 0.5s forwards;">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-[#D4AF37]/80 font-semibold text-[10px] md:text-sm tracking-widest whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 1.5s forwards;">~₹184</span>
                                </div>
                                <span class="text-white/50 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1970</span>
                            </div>

                            <!-- 1980 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-lg bar-fill opacity-60 relative flex justify-center" style="height: 14%; animation: barRise 1s ease-out 0.6s forwards;">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-[#D4AF37]/90 font-bold text-[10px] md:text-sm tracking-widest whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 1.6s forwards;">₹1.3K</span>
                                </div>
                                <span class="text-white/60 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1980</span>
                            </div>

                            <!-- 1990 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-lg bar-fill opacity-70 relative flex justify-center" style="height: 20%; animation: barRise 1s ease-out 0.7s forwards;">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-[#D4AF37] font-bold text-[10px] md:text-sm tracking-widest whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 1.7s forwards;">₹3.2K</span>
                                </div>
                                <span class="text-white/70 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1990</span>
                            </div>

                            <!-- 2000 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-lg bar-fill opacity-80 relative flex justify-center" style="height: 28%; animation: barRise 1.2s ease-out 0.8s forwards;">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-[#E6C65C] font-bold text-[11px] md:text-[15px] tracking-widest whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 1.8s forwards;">₹4.4K</span>
                                </div>
                                <span class="text-white/80 text-[11px] md:text-xs font-bold mt-auto absolute -bottom-8 tracking-widest">2000</span>
                            </div>

                            <!-- 2010 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-lg bar-fill opacity-90 relative flex justify-center" style="height: 40%; animation: barRise 1.2s ease-out 0.9s forwards;">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-[#F2CA50] font-bold text-[11px] md:text-base tracking-widest whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 1.9s forwards;">₹18.5K</span>
                                </div>
                                <span class="text-white/90 text-[11px] md:text-sm font-bold mt-auto absolute -bottom-8 tracking-widest">2010</span>
                            </div>

                            <!-- 2020 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-lg bar-fill opacity-100 relative flex justify-center" style="height: 58%; animation: barRise 1.5s ease-out 1.0s forwards;">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-white font-black text-xs md:text-base tracking-widest drop-shadow-md whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 2.0s forwards; text-shadow: 0 0 8px rgba(242,202,80,0.5);">₹47K</span>
                                </div>
                                <span class="text-white text-xs md:text-sm font-black mt-auto absolute -bottom-8 tracking-widest">2020</span>
                            </div>

                            <!-- 2024 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[50px] rounded-t-lg bar-fill opacity-100 relative flex justify-center" style="height: 72%; animation: barRise 1.5s ease-out 1.1s forwards;">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-white font-black text-sm md:text-lg tracking-widest drop-shadow-lg whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 2.1s forwards; text-shadow: 0 0 10px rgba(242,202,80,0.7);">₹74K+</span>
                                </div>
                                <span class="text-white text-sm md:text-base font-black mt-auto absolute -bottom-8 tracking-widest">2024</span>
                            </div>

                            <!-- 2025 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[50px] rounded-t-lg bar-fill opacity-100 relative flex justify-center" style="height: 85%; animation: barRise 1.5s ease-out 1.2s forwards; background: linear-gradient(to top, #D4AF37, #FFF8D6);">
                                    <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-2 text-white font-black text-base md:text-xl tracking-widest drop-shadow-xl whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 2.2s forwards; text-shadow: 0 0 12px rgba(212,175,55,1);">₹98K+</span>
                                </div>
                                <span class="text-white text-sm md:text-base font-black mt-auto absolute -bottom-8 tracking-widest">2025</span>
                            </div>

                            <!-- 2026 PEAK -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[42px] md:max-w-[60px] rounded-t-xl peak-bar opacity-100 relative flex justify-center z-10" style="height: 100%; animation: barRise 1.8s cubic-bezier(0.34, 1.56, 0.64, 1) 1.3s forwards;">
                                   <div class="absolute inset-0 bg-white/20 rounded-t-xl"></div> 
                                   <span class="price-label absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-3 text-white font-black text-xl md:text-2xl tracking-widest drop-shadow-2xl z-20 whitespace-nowrap" style="animation: fadeOpac 0.5s ease-out 2.5s forwards; text-shadow: 0 0 15px rgba(242,202,80,1);">₹1.5L+</span>
                                </div>
                                <span class="text-[#F2CA50] text-[15px] md:text-xl font-black mt-auto absolute -bottom-9 tracking-widest drop-shadow-[0_0_8px_rgba(242,202,80,0.6)]">2026</span>
                            </div>

                        </div>"""

    # We need to replace the flex container down to the closing div of the flex container
    start_tag = r'<div class="flex items-end justify-between min-w-\[800px\] h-\[400px\] md:h-\[500px\] gap-2 md:gap-4 mt-8 px-4 border-b-2 border-white/10">'
    end_tag = r'</div>\s*</div>\s*</div>'
    
    # regex search to replace the entire chunk
    pattern = re.compile(start_tag + r'.*?' + end_tag, re.DOTALL)
    
    if pattern.search(content):
        # We also need to inject fadeOpac keyframes
        new_style = """
                            @keyframes fadeOpac {
                                from { opacity: 0; transform: translate(-50%, 10px); }
                                to { opacity: 1; transform: translate(-50%, 0); }
                            }
                            
                            @keyframes barRise {
                                from { height: 0; opacity: 0; }
                                to { opacity: 1; }
                            }
                        </style>"""
        content = content.replace('@keyframes barRise {\n                                from { height: 0; opacity: 0; }\n                                to { opacity: 1; }\n                            }\n                        </style>', new_style)
        
        # In CSS hover group, remove transform translatey on the label, because we now center the label using translate-x
        content = content.replace("""
                            .hover-group:hover .price-label {
                                opacity: 1;
                                transform: translateY(-5px);
                                color: #FFF;
                                text-shadow: 0 0 10px rgba(242,202,80,0.8);
                            }""", """
                            .hover-group:hover .price-label {
                                color: #FFF;
                                text-shadow: 0 0 15px rgba(242,202,80,1);
                            }""")

        new_content = re.sub(pattern, chart_html + "\n                    </div>\n                </div>", content)
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(new_content)
        print("Labels successfully fixed and injected!")
    else:
        print("Could not match the regex pattern.")

if __name__ == '__main__':
    fix_bar_chart()
