// 1. डेटाबेस रिकॉर्ड्स फ़िल्टर और 3D रेंडर मैट्रिक्स
async function getRecommendations() {
    const budget = document.getElementById('budget').value;
    const price = document.getElementById('price').value;
    const brand = document.getElementById('brand').value;
    const camera = document.getElementById('camera').value;
    const ram = document.getElementById('ram').value;
    const battery = document.getElementById('battery').value;
    const model_name = document.getElementById('model_name').value;

    const response = await fetch('/api/recommend', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ budget, price, brand, camera, ram, battery, model_name })
    });

    const data = await response.json();
    const grid = document.getElementById('results-grid');
    grid.innerHTML = '';

    if (data.length === 0) {
        grid.innerHTML = `
            <div class="col-12 text-center py-20 text-slate-600">
                <p class="text-sm font-medium">Zero database hits detected matching the active parameter configuration.</p>
            </div>`;
        return;
    }

    data.forEach(phone => {
        const col = document.createElement('div');
        col.className = 'col-md-6 col-sm-12';
        col.innerHTML = `
            <div class="bg-[#101726] rounded-2xl p-4 border border-white/5 card-3d flex flex-col h-100 shadow-lg">
                <div class="flex justify-between items-start mb-3">
                    <span class="bg-blue-500/10 text-blue-400 text-[10px] font-bold px-2.5 py-1 rounded-md uppercase tracking-wider border border-blue-500/10">${phone.brand}</span>
                    <span class="text-emerald-400 font-display font-bold text-base">₹${phone.price.toLocaleString('en-IN')}</span>
                </div>
                <h4 class="font-display font-bold text-white text-sm mb-4 flex-1 tracking-wide">${phone.model}</h4>
                
                <div class="grid grid-cols-2 gap-x-4 gap-y-2 text-[11px] text-slate-400 border-t border-white/5 pt-3">
                    <div class="flex items-center space-x-1.5">
                        <span class="text-blue-400">💾</span>
                        <span>RAM: <strong class="text-slate-200">${phone.ram || 'N/A'}</strong></span>
                    </div>
                    <div class="flex items-center space-x-1.5">
                        <span class="text-purple-400">🔋</span>
                        <span>Battery: <strong class="text-slate-200">${phone.battery || 'N/A'}</strong></span>
                    </div>
                    <div class="flex items-center space-x-1.5">
                        <span class="text-cyan-400">📷</span>
                        <span>Rear: <strong class="text-slate-200">${phone.back_camera || 'N/A'}</strong></span>
                    </div>
                    <div class="flex items-center space-x-1.5">
                        <span class="text-amber-400">🤳</span>
                        <span>Front: <strong class="text-slate-200">${phone.front_camera || 'N/A'}</strong></span>
                    </div>
                </div>
            </div>
        `;
        grid.appendChild(col);
    });
}

// 2. चैट इंटरैक्शन सबमिशन कोर
async function sendMessage() {
    const inputEl = document.getElementById('chat-input');
    const msgText = inputEl.value.trim();
    if (!msgText) return;

    appendMessage(msgText, 'user-msg');
    inputEl.value = '';

    const response = await fetch('/api/chatbot', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: msgText })
    });

    const data = await response.json();
    appendMessage(data.reply, 'bot-msg');
}

function appendMessage(text, className) {
    const messagesContainer = document.getElementById('chat-messages');
    const msgDiv = document.createElement('div');

    if (className === 'user-msg') {
        msgDiv.className = 'flex justify-end w-full';
        msgDiv.innerHTML = `<div class="bg-gradient-to-r from-neonBlue to-cyberPurple text-white text-xs p-3 rounded-2xl rounded-tr-none max-w-[85%] text-left shadow-md leading-relaxed">${text}</div>`;
    } else {
        msgDiv.className = 'flex justify-start w-full';
        msgDiv.innerHTML = `<div class="bg-[#12192c] border border-white/5 text-slate-300 p-3.5 rounded-2xl rounded-tl-none max-w-[85%] text-left shadow-sm leading-relaxed">${text}</div>`;
    }

    messagesContainer.appendChild(msgDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}