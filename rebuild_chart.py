import re

def rewrite_chart():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # Define the perfectly clean fintech minimal UI chart
    chart_html = """                <!-- Premium Bar Chart Redesign -->
                <div class="mt-12 w-full max-w-[1200px] mx-auto bg-gradient-to-br from-[#0B0B0B] to-[#0F172A] border border-[#D4AF37]/20 rounded-3xl p-6 md:p-12 shadow-[0_20px_50px_rgba(0,0,0,0.6)] relative overflow-hidden">
                    
                    <!-- Title Section -->
                    <div class="mb-10 text-left relative z-20">
                        <div class="flex items-center gap-3 mb-2">
                            <span class="w-2.5 h-2.5 rounded-full bg-[#D4AF37] animate-pulse shadow-[0_0_10px_#D4AF37]"></span>
                            <h3 class="text-white font-headline font-bold text-2xl md:text-3xl tracking-tight leading-none drop-shadow-md m-0">
                                Gold Growth Over Time
                            </h3>
                        </div>
                        <p class="text-[#B0B0B0]/80 font-body text-sm md:text-base ml-5 max-w-sm">
                            A visual representation of gold price trends in India (1925–2026)
                        </p>
                    </div>

                    <!-- Inner Chart Container -->
                    <div class="relative z-10 w-full overflow-x-auto snap-x pb-4 md:pb-0 scrollbar-hide" style="-ms-overflow-style: none; scrollbar-width: none;">
                        <style>
                            .scrollbar-hide::-webkit-scrollbar { display: none; }
                            
                            .bar-unified {
                                background: linear-gradient(to top, #D4AF37, #FFD700, #FFF2B0);
                                transition: all 0.4s ease-out;
                            }
                            
                            .hover-group:hover .bar-unified {
                                filter: brightness(1.2);
                                transform: scaleY(1.02);
                                transform-origin: bottom;
                            }
                            
                            @keyframes barRiseUp {
                                from { height: 0; opacity: 0; }
                                to { opacity: 1; }
                            }

                            @keyframes fadePill {
                                from { opacity: 0; transform: translate(-50%, 10px); }
                                to { opacity: 1; transform: translate(-50%, 0); }
                            }
                        </style>
                        
                        <div class="flex items-end justify-between min-w-[800px] h-[300px] md:h-[400px] gap-2 md:gap-4 mt-8 px-4 border-b border-white/20 relative">
                        
                            <!-- 1925 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-[10px] bar-unified opacity-[0.3]" style="height: 5%; animation: barRiseUp 1.2s ease-out forwards;"></div>
                                <span class="text-white/40 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1925</span>
                            </div>

                            <!-- 1935 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-[10px] bar-unified opacity-[0.3]" style="height: 6%; animation: barRiseUp 1.2s ease-out 0.1s forwards;"></div>
                                <span class="text-white/40 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1935</span>
                            </div>

                            <!-- 1945 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-[10px] bar-unified opacity-[0.4]" style="height: 8%; animation: barRiseUp 1.2s ease-out 0.2s forwards;"></div>
                                <span class="text-white/40 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1945</span>
                            </div>

                            <!-- 1955 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-[10px] bar-unified opacity-[0.4]" style="height: 7%; animation: barRiseUp 1.2s ease-out 0.3s forwards;"></div>
                                <span class="text-white/40 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1955</span>
                            </div>

                            <!-- 1965 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-[10px] bar-unified opacity-[0.5]" style="height: 8%; animation: barRiseUp 1.2s ease-out 0.4s forwards;"></div>
                                <span class="text-white/40 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1965</span>
                            </div>

                            <!-- 1970 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-[10px] bar-unified opacity-[0.5]" style="height: 10%; animation: barRiseUp 1.2s ease-out 0.5s forwards;"></div>
                                <span class="text-white/50 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1970</span>
                            </div>

                            <!-- 1980 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-[10px] bar-unified opacity-[0.6]" style="height: 14%; animation: barRiseUp 1.2s ease-out 0.6s forwards;"></div>
                                <span class="text-white/60 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1980</span>
                            </div>

                            <!-- 1990 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-[10px] bar-unified opacity-[0.7]" style="height: 20%; animation: barRiseUp 1.2s ease-out 0.7s forwards;"></div>
                                <span class="text-white/70 text-[10px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">1990</span>
                            </div>

                            <!-- 2000 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-[10px] bar-unified opacity-[0.8]" style="height: 28%; animation: barRiseUp 1.2s ease-out 0.8s forwards;"></div>
                                <span class="text-white/80 text-[11px] md:text-xs font-semibold mt-auto absolute -bottom-8 tracking-widest">2000</span>
                            </div>

                            <!-- 2010 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-[10px] bar-unified opacity-[0.9]" style="height: 40%; animation: barRiseUp 1.2s ease-out 0.9s forwards;"></div>
                                <span class="text-white/90 text-[11px] md:text-sm font-semibold mt-auto absolute -bottom-8 tracking-widest">2010</span>
                            </div>

                            <!-- 2020 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[45px] rounded-t-[10px] bar-unified opacity-100" style="height: 58%; animation: barRiseUp 1.2s ease-out 1.0s forwards;"></div>
                                <span class="text-white text-[11px] md:text-sm font-semibold mt-auto absolute -bottom-8 tracking-widest">2020</span>
                            </div>

                            <!-- 2024 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[50px] rounded-t-[10px] bar-unified opacity-100 shadow-[0_0_10px_rgba(212,175,55,0.2)]" style="height: 72%; animation: barRiseUp 1.2s ease-out 1.1s forwards;"></div>
                                <span class="text-white text-sm md:text-base font-semibold mt-auto absolute -bottom-8 tracking-widest">2024</span>
                            </div>

                            <!-- 2025 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[36px] md:max-w-[50px] rounded-t-[10px] bar-unified opacity-100 shadow-[0_0_15px_rgba(212,175,55,0.3)]" style="height: 85%; animation: barRiseUp 1.2s ease-out 1.2s forwards;"></div>
                                <span class="text-white text-sm md:text-base font-bold mt-auto absolute -bottom-8 tracking-widest">2025</span>
                            </div>

                            <!-- 2026 PEAK -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <!-- Background ambient radial glow -->
                                <div class="absolute bottom-0 w-full h-[120%] bg-[#FFD700] blur-[40px] opacity-[0.15] pointer-events-none z-0"></div>

                                <div class="w-full max-w-[42px] md:max-w-[60px] rounded-t-xl opacity-100 relative flex justify-center z-10 shadow-[0_0_20px_rgba(212,175,55,0.4)]" style="height: 100%; animation: barRiseUp 1.5s cubic-bezier(0.34, 1.56, 0.64, 1) 1.3s forwards; background: linear-gradient(to top, #D4AF37, #FFD700, #FFF2B0);">
                                   <div class="absolute inset-0 bg-white/10 rounded-t-xl mix-blend-overlay"></div> 
                                   
                                   <!-- Floating Pill Label -->
                                   <div class="absolute bottom-full left-1/2 opacity-0 -translate-x-1/2 mb-4 z-20 whitespace-nowrap" style="animation: fadePill 0.5s ease-out 2.5s forwards;">
                                       <div class="bg-[#111] border border-[#D4AF37] px-4 py-2 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_20px_rgba(212,175,55,0.3)] flex items-center justify-center">
                                            <span class="text-transparent bg-clip-text bg-gradient-to-r from-[#FFF8DC] to-[#D4AF37] font-black text-xs md:text-sm tracking-widest drop-shadow-md">₹1,50,000+ (PEAK)</span>
                                       </div>
                                       <!-- Small connector triangle -->
                                       <div class="w-0 h-0 border-l-[6px] border-l-transparent border-r-[6px] border-r-transparent border-t-[6px] border-t-[#D4AF37] absolute -bottom-[6px] left-1/2 -translate-x-1/2 opacity-90"></div>
                                   </div>
                                </div>
                                <span class="text-[#FFD700] text-[15px] md:text-xl font-black mt-auto absolute -bottom-9 tracking-widest drop-shadow-[0_0_10px_rgba(255,215,0,0.6)] z-20">2026</span>
                            </div>

                        </div>
                    </div>
                </div>"""

    # We need to replace from the "<!-- Premium Bar Chart Redesign -->" up to </section>
    start_tag = r'<!-- Premium Bar Chart Redesign -->'
    
    # regex search to replace the entire chunk
    pattern = re.compile(start_tag + r'.*?</section>', re.DOTALL)
    
    if pattern.search(content):
        new_content = pattern.sub(chart_html + "\n        </section>", content)
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(new_content)
        print("Minimal Fintech Bar Chart successfully injected!")
    else:
        print("Could not match the regex pattern.")

if __name__ == '__main__':
    rewrite_chart()
