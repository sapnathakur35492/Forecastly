import re
import os

filepath = 'templates/index.html'
with open(filepath, 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Add Google Login Stub
google_btn = """
<div style="margin:1rem 0;display:flex;align-items:center;justify-content:center;gap:0.5rem">
    <div style="flex:1;height:1px;background:var(--gray-200)"></div>
    <span style="font-size:0.75rem;color:var(--gray-500)">OR</span>
    <div style="flex:1;height:1px;background:var(--gray-200)"></div>
</div>
<button onclick="alert('Google Auth integration pending backend OAuth setup.')" style="width:100%;padding:0.9rem;border-radius:12px;background:#fff;border:1px solid var(--gray-200);color:#333;font-weight:700;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:0.5rem">
    <svg width="18" height="18" viewBox="0 0 24 24"><path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/><path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/><path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/><path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/></svg> Continue with Google
</button>
"""
html = html.replace('</button>\n                    <p class="gate-hint" id="gateCodeHint">', f'</button>\n{google_btn}\n<p class="gate-hint" id="gateCodeHint">')

# 2. Add Plan Toggle to Builder
plan_html = """
<div style="background:white;border-radius:16px;padding:1.5rem;box-shadow:0 4px 20px rgba(0,0,0,0.03);margin-bottom:1.5rem">
    <h3 style="margin-bottom:1rem;font-size:1.1rem;color:var(--navy)">Select License Plan</h3>
    <div style="display:flex;gap:1rem" id="planToggles">
        <button id="btn-plan-basic" onclick="setPlan('basic')" style="flex:1;padding:1rem;border-radius:12px;border:2px solid var(--accent);background:var(--gray-50);cursor:pointer;text-align:left">
            <div style="font-weight:800;color:var(--navy)">Basic</div>
            <div style="font-size:0.75rem;color:var(--gray-500)">Segment Names Only</div>
        </button>
        <button id="btn-plan-professional" onclick="setPlan('professional')" style="flex:1;padding:1rem;border-radius:12px;border:2px solid transparent;background:var(--gray-50);cursor:pointer;text-align:left">
            <div style="font-weight:800;color:var(--navy)">Professional</div>
            <div style="font-size:0.75rem;color:var(--gray-500)">+ Subsegments</div>
        </button>
        <button id="btn-plan-enterprise" onclick="setPlan('enterprise')" style="flex:1;padding:1rem;border-radius:12px;border:2px solid transparent;background:var(--gray-50);cursor:pointer;text-align:left">
            <div style="font-weight:800;color:var(--navy)">Enterprise</div>
            <div style="font-size:0.75rem;color:var(--gray-500)">Full Regional Tree</div>
        </button>
    </div>
</div>
"""
# insert before "Select Target Regions"
html = html.replace('<h3 style="margin-bottom:1rem;font-size:1.1rem;color:var(--navy)">Select Target Regions</h3>', plan_html + '\n<h3 style="margin-bottom:1rem;font-size:1.1rem;color:var(--navy)">Select Target Regions</h3>')


# 3. Add Dashboard Stats
dash_stats = """
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-bottom:2rem">
    <div style="background:var(--gray-50);padding:1.5rem;border-radius:12px;border-left:4px solid var(--accent)">
        <div style="font-size:0.8rem;color:var(--gray-500);font-weight:700;text-transform:uppercase">Total Reports</div>
        <div style="font-size:2rem;font-weight:800;color:var(--navy)" id="dashTotalReports">0</div>
    </div>
    <div style="background:var(--gray-50);padding:1.5rem;border-radius:12px;border-left:4px solid var(--primary)">
        <div style="font-size:0.8rem;color:var(--gray-500);font-weight:700;text-transform:uppercase">Total Spend</div>
        <div style="font-size:2rem;font-weight:800;color:var(--navy)" id="dashTotalSpend">$0</div>
    </div>
    <div style="background:var(--gray-50);padding:1.5rem;border-radius:12px;border-left:4px solid #F68B1E">
        <div style="font-size:0.8rem;color:var(--gray-500);font-weight:700;text-transform:uppercase">Recent Activity</div>
        <div style="font-size:1.1rem;font-weight:700;color:var(--navy);margin-top:0.5rem" id="dashRecentActivity">None</div>
    </div>
</div>
"""
html = html.replace('<div id="dashReportsList" class="dash-list"></div>', dash_stats + '\n<div id="dashReportsList" class="dash-list"></div>')


# 4. Javascript Replacements
js_plan_logic = """
var currentPlan = 'basic';
function setPlan(plan) {
    currentPlan = plan;
    ['basic', 'professional', 'enterprise'].forEach(p => {
        document.getElementById('btn-plan-' + p).style.borderColor = (p === plan) ? 'var(--accent)' : 'transparent';
    });
    // Dynamically adjust price based on plan
    reportData.mode = plan;
    updatePriceDisplay();
}
"""

js_refresh_seg = """
var activeReportId='';var segTimer;
var loadStep = 0;
var loadMsgs = ["Initializing AI...", "Analyzing market taxonomy...", "Researching commercial viability...", "Structuring hierarchical segments...", "Finalizing output..."];
function advanceLoader(c) {
    if(loadStep < loadMsgs.length) {
        c.innerHTML = '<div style="padding:4rem;text-align:center"><div class="spinner" style="margin:0 auto"></div><p style="margin-top:1.5rem;font-weight:700;color:var(--accent);animation:fade 1s">' + loadMsgs[loadStep] + '</p></div>';
        loadStep++;
        segTimer = setTimeout(() => advanceLoader(c), 1500);
    }
}
async function refreshSeg(){
    var t=document.getElementById('reportTitleInput').value.trim(),c=document.getElementById('segmentationLevels');
    if(!t){currentSegmentation=[];c.innerHTML='<div class="seg-empty">Type a market niche above for AI to generate segments.</div>';return}
    document.getElementById('builderReportTitle').textContent=t;
    clearTimeout(segTimer);
    loadStep = 0;
    advanceLoader(c);
    
    try {
        const res = await fetch('/api/generate/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', 'X-CSRFToken': getCSRF() },
            body: JSON.stringify({ market_name: t })
        });
        const data = await res.json();
        clearTimeout(segTimer);
        activeReportId = data.report_id;
        currentSegmentation = data.segments.map(function(s){ return {name: s.name, items: s.subsegments || s.items || []}; });
        renderInteractiveSegments(c);
        showToast("AI Segmentation complete! You can now edit the results.");
    } catch(e) {
        clearTimeout(segTimer);
        console.error(e);
        c.innerHTML='<div class="seg-empty" style="color:red">Failed to generate AI segments. Check server connection.</div>';
    }
}

function renderInteractiveSegments(container) {
    var h = '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem"><h4 style="color:var(--navy)">Editable Segmentation Tree</h4><button onclick="addSegment()" style="font-size:0.75rem;padding:0.4rem 0.8rem;border:none;border-radius:6px;background:var(--gray-200);cursor:pointer">+ Add Segment</button></div>';
    currentSegmentation.forEach((s, sIdx) => {
        h += `<div class="segment-block" style="background:#fff;border:1px solid var(--gray-200);border-radius:12px;margin-bottom:1rem;overflow:hidden;transition:all 0.3s">
                <div style="background:var(--gray-50);padding:0.8rem 1rem;display:flex;justify-content:space-between;align-items:center;cursor:pointer" onclick="toggleSegTree(${sIdx})">
                    <input type="text" value="${s.name}" onclick="event.stopPropagation()" onchange="updateSegName(${sIdx}, event.target.value)" style="font-weight:800;color:var(--navy);border:none;background:transparent;outline:none;width:80%">
                    <span style="font-size:0.8rem;color:var(--accent)">↕ Expand</span>
                </div>
                <ul id="seg-tree-${sIdx}" style="padding:1rem;margin:0;list-style:none;border-top:1px solid var(--gray-100)">`;
        s.items.forEach((item, iIdx) => {
            h += `<li style="display:flex;align-items:center;margin-bottom:0.5rem;gap:0.5rem">
                    <div style="width:6px;height:6px;border-radius:50%;background:var(--accent)"></div>
                    <input type="text" value="${item}" onchange="updateSubName(${sIdx}, ${iIdx}, event.target.value)" style="flex:1;border:1px solid transparent;padding:0.2rem;border-radius:4px;outline:none;font-size:0.85rem">
                    <button onclick="removeSub(${sIdx}, ${iIdx})" style="background:transparent;border:none;color:red;cursor:pointer;opacity:0.5">✕</button>
                  </li>`;
        });
        h += `<li style="margin-top:0.5rem"><button onclick="addSub(${sIdx})" style="font-size:0.75rem;padding:0.2rem 0.6rem;border:1px solid var(--gray-200);border-radius:4px;background:#fff;cursor:pointer">+ Subsegment</button></li>
             </ul>
              </div>`;
    });
    container.innerHTML = h;
}
function toggleSegTree(idx) {
    var el = document.getElementById('seg-tree-' + idx);
    el.style.display = el.style.display === 'none' ? 'block' : 'none';
}
function updateSegName(sIdx, val) { currentSegmentation[sIdx].name = val; }
function updateSubName(sIdx, iIdx, val) { currentSegmentation[sIdx].items[iIdx] = val; }
function addSub(sIdx) { currentSegmentation[sIdx].items.push("New Subsegment"); renderInteractiveSegments(document.getElementById('segmentationLevels')); }
function removeSub(sIdx, iIdx) { currentSegmentation[sIdx].items.splice(iIdx, 1); renderInteractiveSegments(document.getElementById('segmentationLevels')); }
function addSegment() { currentSegmentation.push({name: "New Custom Segment", items: ["Custom Subsegment"]}); renderInteractiveSegments(document.getElementById('segmentationLevels')); }
"""

# Replace old refreshSeg (previously patched) with new one. I'll just append it to the end of the script to override it safely.
# But wait, to modify `updatePriceDisplay` and `processPayment` properly:
js_price_logic = """
function updatePriceDisplay() {
    let subtotal = 0;
    let count = reportData.items.length;
    subtotal = count * 20; // Basic base per country
    
    if (typeof currentPlan !== 'undefined') {
        if(currentPlan === 'professional') subtotal += 50;
        if(currentPlan === 'enterprise') subtotal += 150;
    }
    
    if(count >= 10) {
        subtotal = 199;
        if(currentPlan === 'enterprise') subtotal = 399;
    }
    if(reportData.isSeg) subtotal += 99;
    
    reportData.total = subtotal;
    const amtEl = document.getElementById('priceLiveAmount');
    if(amtEl) amtEl.textContent = `$${subtotal}`;
    const detEl = document.getElementById('priceLiveDetail');
    if(detEl) detEl.textContent = `${count} territories selected. Plan: ${currentPlan.toUpperCase()}.`;
}
"""

# Replace processPayment to dynamically pass currentPlan and editable currentSegmentation
js_checkout = """
async function processPayment(){
    if(!pendingOrder)return;
    var btn=document.querySelector('.pay-btn-primary');
    var oldText=btn.textContent;
    btn.textContent='Processing Securely...';
    btn.disabled=true;
    try {
        const res = await fetch('/api/order/', {
            method: 'POST',
            headers: {'Content-Type': 'application/json', 'X-CSRFToken': getCSRF()},
            body: JSON.stringify({
                reportId: activeReportId,
                email: verifiedEmail || 'demo@company.com',
                plan: currentPlan, // SEND PLAN
                edited_segments: currentSegmentation, // SEND EDITED SEGMENTS
                base_year: document.getElementById('baseYear').value,
                forecast_year: document.getElementById('forecastPeriod').value,
                metric: document.getElementById('marketMetric').value,
                currency: 'USD',
                has_segmentation: true,
                countries_list: reportData.items.map(x=>x.name).join(','),
                is_global: false,
                total: reportData.total
            })
        });
        const orderData = await res.json();
        if(orderData.order_id) {
            await fetch('/api/order/paid/', {
                method: 'POST',
                headers: {'Content-Type': 'application/json', 'X-CSRFToken': getCSRF()},
                body: JSON.stringify({ order_id: orderData.order_id })
            });
            document.getElementById('payContent').style.display='none';
            document.getElementById('successReportId').textContent=orderData.order_id;
            document.getElementById('successReportName').textContent=document.getElementById('reportTitleInput').value;
            document.getElementById('successPkg').textContent=currentPlan.toUpperCase() + ' License';
            document.getElementById('paySuccess').style.display='block';
            showToast("Payment Successful! Excel generation started.");
        } else {
            alert('Order failed');
        }
    } catch(e) {
        console.error(e);
        alert('Payment error');
    }
    btn.textContent=oldText;
    btn.disabled=false;
}

async function refreshDashboard(){
    document.getElementById('dashEmail').textContent=verifiedEmail||'guest@demo.com';
    document.getElementById('profileEmail').textContent=verifiedEmail||'guest@demo.com';
    var rl=document.getElementById('dashReportsList'),ol=document.getElementById('dashOrdersList');
    if(!verifiedEmail){
        rl.innerHTML='<p style="color:#94A3B8;text-align:center;padding:2rem">Log in first.</p>';
        ol.innerHTML='<p style="color:#94A3B8;text-align:center;padding:2rem">Log in first.</p>';
        return;
    }
    try {
        const res = await fetch('/api/order/list/?email='+encodeURIComponent(verifiedEmail));
        const realOrders = await res.json();
        
        let sum = 0;
        realOrders.forEach(o => sum += parseFloat(o.total || 0));
        
        document.getElementById('dashTotalReports').textContent = realOrders.length;
        document.getElementById('dashTotalSpend').textContent = '$' + sum;
        if(realOrders.length > 0) {
            document.getElementById('dashRecentActivity').textContent = 'Purchased: ' + realOrders[0].title;
        }
        
        if(!realOrders.length){
            rl.innerHTML='<p style="color:#94A3B8;text-align:center;padding:2rem">No reports yet. Go to the <a href="#" onclick="showPage(\\'builder\\');return false" style="color:var(--accent);font-weight:600">Report Builder</a> to create your first report.</p>';
            ol.innerHTML='<p style="color:#94A3B8;text-align:center;padding:2rem">No orders yet.</p>';
            return;
        }
        var rh='',oh='';
        realOrders.forEach(function(o){
            let planParam = o.total >= 150 ? 'enterprise' : 'basic';
            rh+='<div class="order-row" style="background:#fff;border:1px solid var(--gray-200);border-radius:8px;padding:1rem;margin-bottom:0.5rem;display:flex;align-items:center;justify-content:space-between"><span class="order-id" style="font-weight:700">'+o.id+'</span><span class="order-title">'+o.title+'</span><span class="order-status paid" style="color:green">✓ Paid</span><span class="order-price" style="font-weight:700">$' + o.total + '</span><button onclick="window.location.href=\\'/api/download/'+o.reportId+'/'+planParam+'/?email='+encodeURIComponent(verifiedEmail)+'\\'" style="margin-left:auto;padding:0.4rem 0.8rem;background:var(--accent);color:white;border:none;border-radius:6px;cursor:pointer;font-size:0.75rem">Download Excel</button></div>';
            oh+='<div class="order-row" style="padding:1rem;border-bottom:1px solid var(--gray-200);display:flex;justify-content:space-between"><span>'+o.id+'</span><b>$'+o.total+'</b></div>';
        });
        rl.innerHTML=rh;
        ol.innerHTML=oh;
    } catch(e) {
        console.error(e);
    }
}
"""

all_js_override = f"\n<style>@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}</style>\n<script>\n{js_plan_logic}\n{js_refresh_seg}\n{js_price_logic}\n{js_checkout}\n</script>\n</body>"

html = html.replace('</body>', all_js_override)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(html)
print("Patch successfully applied!")
