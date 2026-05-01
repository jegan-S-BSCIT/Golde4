import re

def build_premium_barchart():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # Define the new premium UI bar chart
    chart_html = """                <!-- Premium Bar Chart Redesign -->
                <div class="mt-12 w-full max-w-[1200px] mx-auto bg-[#0A0A0A]/80 border border-white/5 rounded-3xl p-6 md:p-12 shadow-[0_20px_50px_rgba(0,0,0,0.5)] backdrop-blur-xl relative overflow-hidden">
                    
                    <!-- Decorative subtle grid -->
                    <div class="absolute inset-0 z-0 pointer-events-none flex flex-col justify-between opacity-10">
                        <div class="w-full h-px bg-white mt-[10%]"></div>
                        <div class="w-full h-px bg-white mt-[20%]"></div>
                        <div class="w-full h-px bg-white mt-[20%]"></div>
                        <div class="w-full h-px bg-white mt-[20%]"></div>
                    </div>

                    <!-- Inner Chart Container -->
                    <div class="relative z-10 w-full overflow-x-auto snap-x pb-4 md:pb-0 scrollbar-hide" style="-ms-overflow-style: none; scrollbar-width: none;">
                        <style>
                            .scrollbar-hide::-webkit-scrollbar { display: none; }
                            
                            .bar-fill {
                                transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
                                background: linear-gradient(to top, #B38728, #F2CA50);
                            }
                            
                            .hover-group:hover .bar-fill {
                                filter: brightness(1.3) drop-shadow(0 0 15px rgba(242,202,80,0.6));
                                transform: scaleY(1.02);
                                transform-origin: bottom;
                            }
                            
                            .hover-group:hover .price-label {
                                opacity: 1;
                                transform: translateY(-5px);
                                color: #FFF;
                                text-shadow: 0 0 10px rgba(242,202,80,0.8);
                            }
                            
                            .peak-bar {
                                background: linear-gradient(to top, #D4AF37, #FFF);
                                box-shadow: 0 0 20px rgba(242,202,80,0.4);
                                animation: peakPulse 3s infinite alternate;
                            }
                            
                            @keyframes peakPulse {
                                0% { box-shadow: 0 0 15px rgba(212,175,55,0.3); }
                                100% { box-shadow: 0 0 35px rgba(242,202,80,0.6); }
                            }
                            
                            @keyframes barRise {
                                from { height: 0; opacity: 0; }
                                to { opacity: 1; }
                            }
                        </style>
                        
                        <div class="flex items-end justify-between min-w-[800px] h-[400px] md:h-[500px] gap-2 md:gap-4 mt-8 px-4 border-b-2 border-white/10">
                        
                            <!-- 1925 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-0 md:opacity-60 transition-all duration-300 absolute bottom-full mb-2 text-[#D4AF37] font-bold text-[10px] md:text-xs tracking-wider">~₹18</span>
                                <div class="w-full max-w-[40px] rounded-t-md bar-fill opacity-40" style="height: 2%; animation: barRise 1s ease-out forwards;"></div>
                                <span class="text-white/50 text-[10px] md:text-xs font-semibold mt-4 mb-2 tracking-widest">1925</span>
                            </div>

                            <!-- 1935 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-0 md:opacity-60 transition-all duration-300 absolute bottom-full mb-2 text-[#D4AF37] font-bold text-[10px] md:text-xs tracking-wider">~₹32</span>
                                <div class="w-full max-w-[40px] rounded-t-md bar-fill opacity-40" style="height: 3%; animation: barRise 1s ease-out 0.1s forwards;"></div>
                                <span class="text-white/50 text-[10px] md:text-xs font-semibold mt-4 mb-2 tracking-widest">1935</span>
                            </div>

                            <!-- 1945 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-0 md:opacity-60 transition-all duration-300 absolute bottom-full mb-2 text-[#D4AF37] font-bold text-[10px] md:text-xs tracking-wider">~₹88</span>
                                <div class="w-full max-w-[40px] rounded-t-md bar-fill opacity-40" style="height: 4%; animation: barRise 1s ease-out 0.2s forwards;"></div>
                                <span class="text-white/50 text-[10px] md:text-xs font-semibold mt-4 mb-2 tracking-widest">1945</span>
                            </div>

                            <!-- 1955 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-0 md:opacity-60 transition-all duration-300 absolute bottom-full mb-2 text-[#D4AF37] font-bold text-[10px] md:text-xs tracking-wider">~₹63</span>
                                <div class="w-full max-w-[40px] rounded-t-md bar-fill opacity-40" style="height: 3.5%; animation: barRise 1s ease-out 0.3s forwards;"></div>
                                <span class="text-white/50 text-[10px] md:text-xs font-semibold mt-4 mb-2 tracking-widest">1955</span>
                            </div>

                            <!-- 1965 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-0 md:opacity-60 transition-all duration-300 absolute bottom-full mb-2 text-[#D4AF37] font-bold text-[10px] md:text-xs tracking-wider">~₹71</span>
                                <div class="w-full max-w-[40px] rounded-t-md bar-fill opacity-40" style="height: 4%; animation: barRise 1s ease-out 0.4s forwards;"></div>
                                <span class="text-white/50 text-[10px] md:text-xs font-semibold mt-4 mb-2 tracking-widest">1965</span>
                            </div>

                            <!-- 1970 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-0 md:opacity-60 transition-all duration-300 absolute bottom-full mb-2 text-[#D4AF37] font-bold text-[10px] md:text-xs tracking-wider">~₹184</span>
                                <div class="w-full max-w-[40px] rounded-t-md bar-fill opacity-50" style="height: 6%; animation: barRise 1s ease-out 0.5s forwards;"></div>
                                <span class="text-white/60 text-[10px] md:text-xs font-semibold mt-4 mb-2 tracking-widest">1970</span>
                            </div>

                            <!-- 1980 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-0 md:opacity-60 transition-all duration-300 absolute bottom-full mb-2 text-[#D4AF37] font-bold text-[10px] md:text-xs tracking-wider">₹1.3K</span>
                                <div class="w-full max-w-[40px] rounded-t-md bar-fill opacity-60" style="height: 10%; animation: barRise 1s ease-out 0.6s forwards;"></div>
                                <span class="text-white/70 text-[10px] md:text-xs font-semibold mt-4 mb-2 tracking-widest">1980</span>
                            </div>

                            <!-- 1990 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-0 md:opacity-60 transition-all duration-300 absolute bottom-full mb-2 text-[#D4AF37] font-bold text-[10px] md:text-xs tracking-wider">₹3.2K</span>
                                <div class="w-full max-w-[40px] rounded-t-md bar-fill opacity-70" style="height: 15%; animation: barRise 1s ease-out 0.7s forwards;"></div>
                                <span class="text-white/80 text-[10px] md:text-xs font-semibold mt-4 mb-2 tracking-widest">1990</span>
                            </div>

                            <!-- 2000 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-0 md:opacity-80 transition-all duration-300 absolute bottom-full mb-2 text-[#D4AF37] font-bold text-[11px] md:text-sm tracking-widest">₹4.4K</span>
                                <div class="w-full max-w-[40px] rounded-t-md bar-fill opacity-80" style="height: 22%; animation: barRise 1.2s ease-out 0.8s forwards;"></div>
                                <span class="text-white/90 text-[11px] md:text-sm font-semibold mt-4 mb-2 tracking-widest">2000</span>
                            </div>

                            <!-- 2010 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-0 md:opacity-80 transition-all duration-300 absolute bottom-full mb-2 text-[#D4AF37] font-bold text-[11px] md:text-sm tracking-widest">₹18.5K</span>
                                <div class="w-full max-w-[40px] rounded-t-md bar-fill opacity-90" style="height: 35%; animation: barRise 1.2s ease-out 0.9s forwards;"></div>
                                <span class="text-white text-[11px] md:text-sm font-bold mt-4 mb-2 tracking-widest">2010</span>
                            </div>

                            <!-- 2020 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-100 transition-all duration-300 absolute bottom-full mb-2 text-[#F2CA50] font-black text-xs md:text-base tracking-widest drop-shadow-md">₹47K</span>
                                <div class="w-full max-w-[40px] rounded-t-md bar-fill opacity-100" style="height: 55%; animation: barRise 1.5s ease-out 1.0s forwards;"></div>
                                <span class="text-white text-xs md:text-base font-black mt-4 mb-2 tracking-widest">2020</span>
                            </div>

                            <!-- 2024 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-100 transition-all duration-300 absolute bottom-full mb-2 text-[#F2CA50] font-black text-sm md:text-lg tracking-widest drop-shadow-lg">₹74K+</span>
                                <div class="w-full max-w-[50px] rounded-t-lg bar-fill opacity-100" style="height: 70%; animation: barRise 1.5s ease-out 1.1s forwards;"></div>
                                <span class="text-white text-sm md:text-lg font-black mt-4 mb-2 tracking-widest">2024</span>
                            </div>

                            <!-- 2025 -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-100 transition-all duration-300 absolute bottom-full mb-2 text-white font-black text-base md:text-xl tracking-widest drop-shadow-xl text-shadow-[0_0_10px_#D4AF37]">₹98K+</span>
                                <div class="w-full max-w-[50px] rounded-t-lg bar-fill opacity-100" style="height: 85%; animation: barRise 1.5s ease-out 1.2s forwards; background: linear-gradient(to top, #D4AF37, #FFF8D6);"></div>
                                <span class="text-white text-base md:text-xl font-black mt-4 mb-2 tracking-widest">2025</span>
                            </div>

                            <!-- 2026 PEAK -->
                            <div class="hover-group flex flex-col items-center flex-1 h-full justify-end relative cursor-pointer group">
                                <span class="price-label opacity-100 transition-all duration-300 absolute bottom-full mb-3 text-white font-black text-xl md:text-2xl tracking-widest drop-shadow-2xl z-20 whitespace-nowrap" style="text-shadow: 0 0 15px rgba(242,202,80,1)">₹1.5L+</span>
                                <div class="w-full max-w-[60px] rounded-t-xl peak-bar opacity-100 relative" style="height: 100%; animation: barRise 2s cubic-bezier(0.34, 1.56, 0.64, 1) 1.3s forwards;">
                                   <div class="absolute inset-0 bg-white/20 rounded-t-xl"></div> 
                                </div>
                                <span class="text-[#F2CA50] text-lg md:text-2xl font-black mt-4 mb-2 tracking-widest drop-shadow-[0_0_8px_rgba(242,202,80,0.6)]">2026</span>
                            </div>

                        </div>
                    </div>
                </div>"""

    # We need to replace from the "<!-- Premium Data Table -->" up to </section>
    start_tag = r'<!-- Premium Data Table -->'
    
    # regex search to replace the entire chunk
    pattern = re.compile(start_tag + r'.*?</section>', re.DOTALL)
    
    if pattern.search(content):
        new_content = pattern.sub(chart_html + "\n            </div>\n        </section>", content)
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(new_content)
        print("Premium Bar Chart successfully injected!")
    else:
        print("Could not match the regex pattern. Make sure the table exists.")

if __name__ == '__main__':
    build_premium_barchart()
