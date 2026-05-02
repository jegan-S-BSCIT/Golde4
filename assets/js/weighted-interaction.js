/**
 * Premium Weighted Mouse Interaction System
 * Implements physics-based depth and weight for UI elements.
 */

function applyInteractiveEffect(container) {
    const isChart = container.classList.contains('group/chart');
    
    if (window.getComputedStyle(container).position === 'static' && !isChart) {
        container.style.position = 'relative';
    }
    
    if (!isChart) {
        container.classList.add('weighted-container');
    }

    // 1. Setup Glow
    let glowEl = container.querySelector('.weighted-glow') || container.querySelector('#chart-cursor-glow');
    if (!glowEl) {
        glowEl = document.createElement('div');
        glowEl.className = 'weighted-glow';
        glowEl.style.width = isChart ? '250px' : '300px';
        glowEl.style.height = isChart ? '250px' : '300px';
        container.insertBefore(glowEl, container.firstChild);
    }

    // Layer Setup
    let layer2Elements = [];
    let barsData = []; // Specialized for Chart

    if (isChart) {
        // Chart: Bars (Layer 2) and Tooltips (Layer 3)
        const barContainers = container.querySelectorAll('.chart-bar-container');
        barContainers.forEach(barC => {
            barsData.push({
                container: barC,
                barEl: barC.querySelector('.bar-unified'),
                tooltipHtml: barC.querySelector('.hover-tooltip')?.innerHTML || '',
                centerX: 0,
                scaleY: 1, brightness: 1, glowOpacity: 0
            });
        });
    } else {
        // Cards: Content (Layer 2)
        layer2Elements = Array.from(container.children).filter(child => 
            !child.classList.contains('weighted-glow') && 
            !child.classList.contains('absolute')
        );
        layer2Elements.forEach(child => {
            child.classList.add('weighted-layer-2');
        });
    }

    function updateCenters() {
        if (isChart) {
            barsData.forEach(data => {
                if (data.container) {
                    const rect = data.container.getBoundingClientRect();
                    data.centerX = rect.left + rect.width / 2;
                }
            });
        }
    }

    window.addEventListener('resize', updateCenters);
    setTimeout(updateCenters, 200);

    let activeTooltip = container.querySelector('#chart-active-tooltip');
    if (!activeTooltip) {
        activeTooltip = document.createElement('div');
        activeTooltip.id = 'chart-active-tooltip';
        activeTooltip.className = 'chart-active-tooltip pointer-events-none absolute z-50 top-0 left-0';
        container.insertBefore(activeTooltip, container.firstChild);
    }

    // Physics Engine State
    let mouseX = -1000, mouseY = -1000;
    let targetMouseX = -1000, targetMouseY = -1000;
    let isHovering = false;
    let rafId = null;

    const LERP_FACTOR = 0.08; // Physical weight feel (approx 8%)
    const EFFECT_RADIUS = 200;

    let currentRotateX = 0, currentRotateY = 0;
    let currentNormX = 0, currentNormY = 0;

    function render() {
        // Weighted interpolation (Lag / Weight effect)
        mouseX += (targetMouseX - mouseX) * LERP_FACTOR;
        mouseY += (targetMouseY - mouseY) * LERP_FACTOR;

        const rect = container.getBoundingClientRect();
        const cx = rect.width / 2;
        const cy = rect.height / 2;
        const normTargetX = Math.max(-1, Math.min(1, (mouseX - cx) / cx));
        const normTargetY = Math.max(-1, Math.min(1, (mouseY - cy) / cy));

        currentNormX += (normTargetX - currentNormX) * LERP_FACTOR;
        currentNormY += (normTargetY - currentNormY) * LERP_FACTOR;

        const currentRotateTargetX = currentNormY * 5;
        const currentRotateTargetY = currentNormX * 5;
        const currentBarX = currentNormX * 5;
        const currentBarY = currentNormY * 5;

        // Spotlight movement
        const targetGlowOp = isHovering ? 1 : 0;
        const currentGlowOp = parseFloat(glowEl.style.opacity || 0);
        const newGlowOp = currentGlowOp + (targetGlowOp - currentGlowOp) * LERP_FACTOR;
        glowEl.style.opacity = newGlowOp;
        
        if (newGlowOp > 0.01) {
            glowEl.style.transform = `translate(${mouseX}px, ${mouseY}px) translate(-50%, -50%)`;
        }

        // Container Tilt for Chart
        if (isChart) {
            const transformValue = `perspective(1000px) rotateX(${currentRotateTargetX}deg) rotateY(${currentRotateTargetY}deg)`;
            container.style.transform = transformValue;
            container.style.transformStyle = 'preserve-3d';
            container.style.transition = 'none';
        }

        // Chart Specific Bar Interaction
        if (isChart) {
            let nearestIdx = -1;
            let minDist = Infinity;
            
            if (isHovering) {
                const globalMouseX = rect.left + mouseX;
                barsData.forEach((data, i) => {
                    const dist = Math.abs(globalMouseX - data.centerX);
                    if (dist < minDist) {
                        minDist = dist;
                        nearestIdx = i;
                    }
                });
            }

            barsData.forEach((data, i) => {
                let tScaleY = 1;
                let tBright = 1;
                let tGlow = 0;
                
                if (isHovering) {
                    const globalMouseX = rect.left + mouseX;
                    const dist = Math.abs(globalMouseX - data.centerX);
                    if (dist < EFFECT_RADIUS) {
                        const intensity = 1 - (dist / EFFECT_RADIUS);
                        const eased = intensity * intensity;
                        tScaleY = 1 + eased * 0.04;
                        tBright = 1 + eased * 0.1;
                        tGlow = eased * 0.35;
                    }
                    if (i === nearestIdx && minDist < 80) {
                        tScaleY = 1.05;
                        tBright = 1.12;
                        tGlow = 0.45;
                    }
                }

                data.scaleY += (tScaleY - data.scaleY) * LERP_FACTOR;
                data.brightness += (tBright - data.brightness) * LERP_FACTOR;
                data.glowOpacity += (tGlow - data.glowOpacity) * LERP_FACTOR;

                if (data.barEl) {
                    data.barEl.style.transform = `translate(${currentBarX}px, ${currentBarY}px) scaleY(${data.scaleY})`;
                    data.barEl.style.filter = `brightness(${data.brightness})`;
                    data.barEl.style.boxShadow = `0 0 ${8 + 10 * data.glowOpacity}px rgba(255, 215, 0, ${0.08 + 0.18 * data.glowOpacity})`;
                    data.barEl.style.transition = 'none';
                }
            });

            if (nearestIdx !== -1 && isHovering) {
                const nearestBar = barsData[nearestIdx];
                const barRect = nearestBar.container.getBoundingClientRect();
                const offsetX = barRect.left - rect.left + barRect.width / 2;
                const offsetY = barRect.top - rect.top - 18;
                activeTooltip.innerHTML = `<div class="tooltip-inner">${nearestBar.tooltipHtml}</div>`;
                activeTooltip.style.transform = `translate(${offsetX}px, ${offsetY}px) translate(-50%, -100%)`;
                activeTooltip.style.visibility = 'visible';
                activeTooltip.classList.add('active');
            } else {
                activeTooltip.style.visibility = 'hidden';
                activeTooltip.classList.remove('active');
            }
        }

        // Continue the animation loop while any motion remains
        if (isHovering || newGlowOp > 0.01 || Math.abs(currentNormX) > 0.01 || Math.abs(currentNormY) > 0.01 || (isChart && barsData.some(d => Math.abs(d.scaleY - 1) > 0.01))) {
            rafId = requestAnimationFrame(render);
        } else {
            rafId = null;
        }
    }

    container.addEventListener('mousemove', (e) => {
        if (window.innerWidth > 768) {
            const rect = container.getBoundingClientRect();
            targetMouseX = e.clientX - rect.left;
            targetMouseY = e.clientY - rect.top;
            
            // Normalize for range -1 to 1 calculations (done in render loop for precision)
            
            if (!isHovering) {
                isHovering = true;
                mouseX = targetMouseX; // Snap initial to cursor
                mouseY = targetMouseY;
                updateCenters();
                if (!rafId) rafId = requestAnimationFrame(render);
            }
        }
    });

    container.addEventListener('mouseleave', () => {
        isHovering = false;
    });
}

// Auto-initialize function on required elements
document.addEventListener('DOMContentLoaded', () => {
    // Target ONLY the chart container as requested
    const interactiveContainers = document.querySelectorAll('.group\\/chart');
    interactiveContainers.forEach(applyInteractiveEffect);
});
