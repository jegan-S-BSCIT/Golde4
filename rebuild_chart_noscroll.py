import re

def rewrite_chart_no_scroll():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # Define the perfectly clean fintech minimal UI chart with HOVER interaction, and NO SCROLL
    chart_html = """                <!-- Premium Bar Chart Redesign -->
                <div id="premium-gold-chart" class="mt-12 w-full max-w-[1200px] mx-auto bg-gradient-to-br from-[#0B0B0B] to-[#0F172A] border border-[#D4AF37]/20 rounded-3xl p-6 md:p-12 shadow-[0_20px_50px_rgba(0,0,0,0.6)] relative z-0 overflow-hidden transform-gpu transition-transform duration-500 ease-out" style="perspective: 1200px;">
                    
                    <!-- Title Section -->
                    <div class="mb-6 md:mb-10 text-left relative z-20">
                        <div class="flex items-center gap-3 mb-2">
                            <span class="w-2.5 h-2.5 rounded-full bg-[#D4AF37] animate-pulse shadow-[0_0_10px_#D4AF37]"></span>
                            <h3 class="text-white font-headline font-bold text-xl md:text-3xl tracking-tight leading-none drop-shadow-md m-0">
                                Gold Growth Over Time
                            </h3>
                        </div>
                        <p class="text-[#B0B0B0]/80 font-body text-xs md:text-base ml-5 md:ml-5 max-w-sm">
                            A visual representation of gold price trends (1925–2026)
                        </p>
                    </div>

                    <!-- Inner Chart Container -->
                    <div class="relative z-10 w-full pt-16 md:pt-[60px] pb-4 md:pb-0 pr-4 md:pr-[40px]">
                        <style>
                            /* Clean, premium black + gold theme */
                            .bar-unified {
                                background: linear-gradient(to top, #D4AF37, #FFD700, #FFF2B0);
                                transition: all 0.3s ease-out;
                                /* Smooth rounded bars */
                                border-radius: 8px 8px 0 0 !important;
                                /* Subtler default shadow for a minimal look */
                                box-shadow: 0 0 10px rgba(212, 175, 55, 0.1);
                            }
                            
                            .hover-group:hover .bar-unified {
                                filter: brightness(1.3) drop-shadow(0 0 10px rgba(212,175,55,0.4));
                                transform: scaleY(1.03);
                                transform-origin: bottom;
                            }

                            /* 
                               Label positioning logic:
                               1. display: flex ensures it's permanently visible (no hover needed).
                               2. bottom: 100% aligns the bottom of the label exactly with the top of the bar.
                               3. left: 50% & translateX(-50%) keeps it perfectly centered horizontally.
                               4. padding-bottom: 10px gives the 8-12px proper spacing above the bar.
                            */
                            .hover-tooltip {
                                display: flex !important;
                                flex-direction: column;
                                align-items: center;
                                justify-content: flex-end;
                                position: absolute;
                                bottom: 100% !important;
                                left: 50% !important;
                                transform: translateX(-50%) !important;
                                padding-bottom: 10px !important;
                                margin-bottom: 0 !important;
                                opacity: 1 !important; /* Always visible */
                                pointer-events: none;
                            }
                            
                            /* Clean premium label style - overriding the bubbly tooltip look */
                            .hover-tooltip > div:first-child {
                                background: transparent !important;
                                border: none !important;
                                padding: 0 !important;
                                box-shadow: none !important;
                            }

                            /* Remove clutter (remove the unnecessary tooltip triangle) */
                            .hover-tooltip > div:last-child {
                                display: none !important;
                            }

                            /* Use gold color (#D4AF37) for all standard labels */
                            .hover-tooltip span {
                                color: #D4AF37 !important;
                                font-weight: 700 !important;
                                text-shadow: 0 1px 3px rgba(0,0,0,0.8) !important;
                            }

                            /* Add soft glow and subtle highlight to the latest bar (2026) */
                            /* The 2026 bar is the last child in the flex container */
                            .hover-group:last-child .bar-unified {
                                box-shadow: 0 0 25px rgba(255, 215, 0, 0.6), 0 0 50px rgba(212, 175, 55, 0.3) !important;
                                background: linear-gradient(180deg, #FFF099 0%, #FFD700 30%, #D4AF37 100%) !important;
                                border-radius: 12px 12px 0 0 !important;
                            }

                            /* Highlight the text for the 2026 peak */
                            .hover-group:last-child .hover-tooltip span {
                                color: #FFD700 !important;
                                text-shadow: 0 0 12px rgba(255, 215, 0, 0.8) !important;
                                font-weight: 900 !important;
                            }
                            
                            @keyframes barRiseUp {
                                from { height: 0; opacity: 0; }
                                to { opacity: 1; }
                            }
                        </style>
                        
                        <!-- REMOVED min-w-[800px] and overflow-x-auto to eliminate scrolling.
                             ADDED pt-10 spacing and changed 2026 to 90% height so the label perfectly fits inside the container! -->
                        <div class="flex items-end justify-between w-full h-[350px] md:h-[400px] gap-1 md:gap-4 mt-4 px-2 border-b border-white/20 relative">
                        
                            <!-- 1925 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[45px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-[0.3]" style="height: 5%; animation: barRiseUp 1s ease-out forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37]/50 px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_10px_rgba(212,175,55,0.2)]">
                                            <span class="text-[#D4AF37] font-bold text-[9px] md:text-xs tracking-wider"><span class="opacity-60 font-light">~</span>₹18</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37]/50 absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white/40 text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transition-colors group-hover:text-white transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">1925</span>
                            </div>

                            <!-- 1935 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[45px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-[0.3]" style="height: 6%; animation: barRiseUp 1s ease-out 0.1s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37]/50 px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_10px_rgba(212,175,55,0.2)]">
                                            <span class="text-[#D4AF37] font-bold text-[9px] md:text-xs tracking-wider"><span class="opacity-60 font-light">~</span>₹32</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37]/50 absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white/40 text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transition-colors group-hover:text-white transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">1935</span>
                            </div>

                            <!-- 1945 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[45px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-[0.4]" style="height: 8%; animation: barRiseUp 1s ease-out 0.2s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37]/50 px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_10px_rgba(212,175,55,0.2)]">
                                            <span class="text-[#D4AF37] font-bold text-[9px] md:text-xs tracking-wider"><span class="opacity-60 font-light">~</span>₹88</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37]/50 absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white/40 text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transition-colors group-hover:text-white transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">1945</span>
                            </div>

                            <!-- 1955 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[45px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-[0.4]" style="height: 7%; animation: barRiseUp 1s ease-out 0.3s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37]/50 px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_10px_rgba(212,175,55,0.2)]">
                                            <span class="text-[#D4AF37] font-bold text-[9px] md:text-xs tracking-wider"><span class="opacity-60 font-light">~</span>₹63</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37]/50 absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white/40 text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transition-colors group-hover:text-white transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">1955</span>
                            </div>

                            <!-- 1965 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[45px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-[0.5]" style="height: 8%; animation: barRiseUp 1s ease-out 0.4s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37]/50 px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_10px_rgba(212,175,55,0.2)]">
                                            <span class="text-[#D4AF37] font-bold text-[9px] md:text-xs tracking-wider"><span class="opacity-60 font-light">~</span>₹71</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37]/50 absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white/40 text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transition-colors group-hover:text-white transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">1965</span>
                            </div>

                            <!-- 1970 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[45px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-[0.5]" style="height: 10%; animation: barRiseUp 1s ease-out 0.5s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37]/50 px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_10px_rgba(212,175,55,0.2)]">
                                            <span class="text-[#D4AF37] font-bold text-[9px] md:text-xs tracking-wider"><span class="opacity-60 font-light">~</span>₹184</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37]/50 absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white/50 text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transition-colors group-hover:text-white transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">1970</span>
                            </div>

                            <!-- 1980 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[45px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-[0.6]" style="height: 14%; animation: barRiseUp 1s ease-out 0.6s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37]/80 px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_12px_rgba(212,175,55,0.3)]">
                                            <span class="text-[#D4AF37] font-bold text-[10px] md:text-sm tracking-widest">₹1.3K</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37]/80 absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white/60 text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transition-colors group-hover:text-white transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">1980</span>
                            </div>

                            <!-- 1990 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[45px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-[0.7]" style="height: 20%; animation: barRiseUp 1s ease-out 0.7s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37]/80 px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_12px_rgba(212,175,55,0.3)]">
                                            <span class="text-[#D4AF37] font-bold text-[10px] md:text-sm tracking-widest">₹3.2K</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37]/80 absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white/70 text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transition-colors group-hover:text-white transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">1990</span>
                            </div>

                            <!-- 2000 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[45px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-[0.8]" style="height: 28%; animation: barRiseUp 1s ease-out 0.8s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37] px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_15px_rgba(212,175,55,0.4)]">
                                            <span class="text-[#D4AF37] font-bold text-[10px] md:text-sm tracking-widest">₹4.4K</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37] absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white/80 text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transition-colors group-hover:text-white transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">2000</span>
                            </div>

                            <!-- 2010 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[45px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-[0.9]" style="height: 40%; animation: barRiseUp 1.2s ease-out 0.9s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37] px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_15px_rgba(212,175,55,0.4)]">
                                            <span class="text-[#D4AF37] font-bold text-[10px] md:text-sm tracking-widest">₹18.5K</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37] absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white/90 text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transition-colors group-hover:text-white transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">2010</span>
                            </div>

                            <!-- 2020 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[45px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-100" style="height: 58%; animation: barRiseUp 1.2s ease-out 1.0s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37] px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_20px_rgba(212,175,55,0.5)]">
                                            <span class="text-[#D4AF37] font-bold text-[10px] md:text-sm tracking-widest text-shadow-glow">₹47K</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37] absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">2020</span>
                            </div>

                            <!-- 2024 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[50px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-100 shadow-[0_0_10px_rgba(212,175,55,0.2)]" style="height: 70%; animation: barRiseUp 1.2s ease-out 1.1s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37] px-2 md:px-3 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_20px_rgba(212,175,55,0.5)]">
                                            <span class="text-[#D4AF37] font-black text-[11px] md:text-base tracking-widest drop-shadow-md">₹74K+</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37] absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white text-[8px] md:text-xs font-semibold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">2024</span>
                            </div>

                            <!-- 2025 -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                <div class="w-full max-w-[20px] md:max-w-[50px] rounded-t-md md:rounded-t-[10px] bar-unified opacity-100 shadow-[0_0_15px_rgba(212,175,55,0.3)]" style="height: 80%; animation: barRiseUp 1.2s ease-out 1.2s forwards;">
                                    <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-2 z-30 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37] px-3 md:px-4 py-1 md:py-1.5 rounded-full shadow-[0_5px_15px_rgba(0,0,0,0.8),_0_0_20px_rgba(212,175,55,0.6)]">
                                            <span class="text-white font-black text-[12px] md:text-base tracking-widest drop-shadow-lg text-shadow-[0_0_8px_rgba(212,175,55,1)]">₹98K+</span>
                                       </div>
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[5px] border-l-transparent border-r-[4px] md:border-r-[5px] border-r-transparent border-t-[4px] md:border-t-[5px] border-t-[#D4AF37] absolute -bottom-[4px] text-center md:-bottom-[5px] left-1/2 -translate-x-1/2"></div>
                                    </div>
                                </div>
                                <span class="text-white text-[8px] md:text-xs font-bold mt-auto absolute -bottom-[22px] md:-bottom-8 tracking-widest transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">2025</span>
                            </div>

                            <!-- 2026 PEAK -->
                            <div class="hover-group flex flex-col items-center flex-1 justify-end relative cursor-pointer group h-[calc(100%+35px)]">
                                
                                <!-- Background ambient radial glow ONLY on 2026 -->
                                <div class="absolute bottom-0 w-full h-[100%] bg-[#FFD700] blur-[30px] opacity-[0.2] pointer-events-none z-0"></div>

                                <!-- Set height to 88% to guarantee it doesn't scrape the very top, giving plenty of room for tooltip -->
                                <div class="w-full max-w-[26px] md:max-w-[60px] rounded-t-xl bar-unified opacity-100 relative flex justify-center z-10 shadow-[0_0_20px_rgba(212,175,55,0.4)]" style="height: 88%; animation: barRiseUp 1.5s cubic-bezier(0.34, 1.56, 0.64, 1) 1.3s forwards;">
                                   <div class="absolute inset-0 bg-white/10 rounded-t-xl mix-blend-overlay"></div> 
                                   
                                   <!-- Hover Tooltip Pill (Moves up on hover) -->
                                   <div class="hover-tooltip absolute bottom-full left-1/2 -translate-x-1/2 mb-3 z-40 whitespace-nowrap">
                                       <div class="bg-[#111] border border-[#D4AF37] px-3 md:px-4 py-1.5 md:py-2 rounded-full shadow-[0_5px_15px_rgba(0,0,0,1),_0_0_25px_rgba(212,175,55,0.5)] flex items-center justify-center">
                                            <span class="text-transparent bg-clip-text bg-gradient-to-r from-[#FFF8DC] to-[#FFD700] font-black text-[12px] md:text-base tracking-widest drop-shadow-md">₹1.5L+</span>
                                       </div>
                                       <!-- Tiny downward triangle pointer -->
                                       <div class="w-0 h-0 border-l-[4px] md:border-l-[6px] border-l-transparent border-r-[4px] md:border-r-[6px] border-r-transparent border-t-[4px] md:border-t-[6px] border-t-[#D4AF37] absolute -bottom-[4px] text-center md:-bottom-[6px] left-1/2 -translate-x-1/2 opacity-90"></div>
                                   </div>
                                </div>
                                <span class="text-[#FFD700] text-[10px] md:text-xl font-black mt-auto absolute -bottom-[24px] md:-bottom-9 tracking-widest drop-shadow-[0_0_10px_rgba(255,215,0,0.6)] z-20 group-hover:scale-110 transition-transform transform -rotate-45 md:rotate-0 origin-top-left md:origin-center">2026</span>
                            </div>

                        </div>
                    </div>
                </div>
                
                <script>
                    document.addEventListener("DOMContentLoaded", () => {
                        const chartContainer = document.getElementById('premium-gold-chart');
                        if (!chartContainer) return;

                        // 5. CURSOR GLOW
                        const glow = document.createElement('div');
                        glow.className = 'chart-cursor-glow';
                        chartContainer.insertBefore(glow, chartContainer.firstChild);

                        chartContainer.style.transformStyle = 'preserve-3d';
                        
                        const bars = chartContainer.querySelectorAll('.bar-unified');

                        let targetX = 0, targetY = 0;
                        let currentX = 0, currentY = 0;
                        let isHovering = false;
                        let rafId = null;

                        chartContainer.addEventListener('mousemove', (e) => {
                            isHovering = true;
                            const rect = chartContainer.getBoundingClientRect();
                            
                            // Raw mouse position
                            const mouseX = e.clientX - rect.left;
                            const mouseY = e.clientY - rect.top;

                            // 1. MOUSE TRACKING (Normalized -1 to 1)
                            targetX = (mouseX / rect.width) * 2 - 1;
                            targetY = (mouseY / rect.height) * 2 - 1;

                            // Glow follows cursor instantly
                            glow.style.opacity = '1';
                            glow.style.transform = `translate(calc(-50% + ${mouseX}px), calc(-50% + ${mouseY}px))`;
                            
                            if (!rafId) animate();
                        });

                        chartContainer.addEventListener('mouseleave', () => {
                            isHovering = false;
                            glow.style.opacity = '0';
                            targetX = 0;
                            targetY = 0;
                            
                            if (!rafId) animate();
                        });

                        function animate() {
                            // 4. WEIGHTED MOTION
                            currentX += (targetX - currentX) * 0.08;
                            currentY += (targetY - currentY) * 0.08;

                            // 2. 3D TILT EFFECT
                            const rotateX = currentY * 5; 
                            const rotateY = currentX * 5;
                            chartContainer.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;

                            // 3. PARALLAX MOVEMENT
                            const moveX = currentX * 5;
                            const moveY = currentY * 5;
                            bars.forEach(bar => {
                                bar.style.transform = `translate3d(${moveX}px, ${moveY}px, 10px)`;
                            });

                            // 6. RESET BEHAVIOR
                            if (!isHovering && Math.abs(currentX) < 0.001 && Math.abs(currentY) < 0.001) {
                                chartContainer.style.transform = '';
                                bars.forEach(bar => bar.style.transform = '');
                                rafId = null;
                                return;
                            }

                            // 7. PERFORMANCE
                            rafId = requestAnimationFrame(animate);
                        }
                    });
                </script>"""

    # We need to replace from the "<!-- Premium Bar Chart Redesign -->" up to </section>
    start_tag = r'<!-- Premium Bar Chart Redesign -->'
    
    # regex search to replace the entire chunk
    pattern = re.compile(start_tag + r'.*?</section>', re.DOTALL)
    
    if pattern.search(content):
        # Prevent double-rendering if there's any stray closing div
        new_content = pattern.sub(chart_html + "\n        </section>", content)
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(new_content)
        print("Responsive Non-Scrolling Hover Chart successfully injected!")
    else:
        print("Could not match the regex pattern.")

if __name__ == '__main__':
    rewrite_chart_no_scroll()
