function getApiBase() {
  // Clear any cached port first
  window.localStorage.removeItem("SLMBOT_API_PORT");
  window.localStorage.removeItem("SLMBOT_API_BASE");
  
  const override = window.localStorage.getItem("SLMBOT_API_BASE");
  if (override && override.trim()) return override.trim().replace(/\/+$/, "");

  // Use port 8080 for backend
  const port = "8080";
  const proto = window.location.protocol;
  const host = window.location.hostname;
  return `${proto}//${host}:${port}`;
}

// Wait for DOM to be ready before initializing
function initializeApp() {
  console.log('🚀 Initializing SLBot app...');
  
  const API_BASE = getApiBase();

  const els = {
    phoneInput: document.getElementById("phoneInput"),
    dialBtn: document.getElementById("dialBtn"),
    startCallBtn: document.getElementById("startCallBtn"),
    endCallBtn: document.getElementById("endCallBtn"),
    testMicBtn: document.getElementById("testMicBtn"),
    textInput: document.getElementById("textInput"),
    sendBtn: document.getElementById("sendBtn"),
    status: document.getElementById("status"),
    callId: document.getElementById("callId"),
    apiBase: document.getElementById("apiBase"),
    chat: document.getElementById("chat"),
    kbSource: document.getElementById("kbSource"),
    kbText: document.getElementById("kbText"),
    kbIngestBtn: document.getElementById("kbIngestBtn"),
    kbSeedBtn: document.getElementById("kbSeedBtn"),
  };

  // Check if all critical elements are found
  const missingElements = [];
  Object.keys(els).forEach(key => {
    if (!els[key] && (key === 'phoneInput' || key === 'dialBtn' || key === 'status' || key === 'chat')) {
      missingElements.push(key);
    }
  });

  if (missingElements.length > 0) {
    console.error('❌ Missing critical elements:', missingElements);
    alert('Error: Some required elements are missing from the page. Please refresh the page.');
    return;
  }

  console.log('✅ All elements found, initializing app...');

  let callId = null;
  let recognition = null;
  let inactivityTimer = null;
  let lastUserSpeech = 0;
  let isProcessing = false;

  function setStatus(text) {
    els.status.textContent = text;
    const voiceIndicator = document.getElementById('voiceIndicator');
    
    if (text === 'Listening...') {
      voiceIndicator.classList.remove('inactive');
      voiceIndicator.classList.add('listening');
    } else {
      voiceIndicator.classList.add('inactive');
      voiceIndicator.classList.remove('listening');
    }
  }

function resetInactivityTimer() {
  clearTimeout(inactivityTimer);
  inactivityTimer = setTimeout(() => {
    addMessage("system", "Call ended due to inactivity (60s).");
    endCall();
  }, 60000);
}

function clearInactivityTimer() {
  clearTimeout(inactivityTimer);
}

function startContinuousListening() {
  if (!recognition) recognition = initSpeechRecognition();
  if (!recognition) {
    console.warn("SpeechRecognition not available");
    alert("SpeechRecognition not available. Use Chrome or type your question.");
    return;
  }
  
  let isBotSpeaking = false;
  
  recognition.onresult = async (event) => {
    console.log("Speech recognition event received");
    
    try {
      const result = event.results[event.results.length - 1];
      const transcript = result[0].transcript;
      const confidence = result[0].confidence;
      const isFinal = result.isFinal;
      
      console.log("Transcript:", transcript);
      console.log("Confidence:", confidence);
      console.log("Is Final:", isFinal);
      
      if (!isFinal) {
        console.log("Waiting for final result...");
        return;
      }
      
      if (!transcript || transcript.trim().length < 2) {
        console.log("Transcript too short or empty");
        return;
      }
      
      if (isBotSpeaking) {
        console.log("Bot is speaking, ignoring user speech");
        return;
      }
      
      if (isProcessing) {
        console.log("Already processing, ignoring duplicate");
        return;
      }
      
      const now = Date.now();
      if (now - lastUserSpeech < 800) {
        console.log("Too soon after last speech, ignoring");
        return;
      }
      lastUserSpeech = now;
      
      isProcessing = true;
      console.log("Processing speech:", transcript);
      await sendText(transcript);
      isProcessing = false;
      console.log("Processing complete");
      
    } catch (e) {
      console.error("Speech processing error:", e);
      setStatus("Error");
      isProcessing = false;
      alert("Speech processing error: " + e.message);
    }
  };
  
  recognition.onerror = (err) => {
    console.error("SpeechRecognition error:", err);
    setStatus("Idle");
  };
  
  recognition.onstart = () => {
    console.log("SpeechRecognition started");
    setStatus("Listening...");
  };
  
  recognition.onend = () => {
    console.log("SpeechRecognition ended");
    setStatus("Idle");
    
    if (callId) {
      setTimeout(() => {
        try {
          recognition.start();
          setStatus("Listening...");
        } catch (e) {
          console.error("Restart mic error:", e);
        }
      }, 200);
    }
  };
  
  const originalSpeak = window.speechSynthesis.speak;
  window.speechSynthesis.speak = function(utterance) {
    isBotSpeaking = true;
    utterance.onend = () => {
      isBotSpeaking = false;
      console.log("Bot finished speaking");
    };
    return originalSpeak.call(this, utterance);
  };
  
  navigator.mediaDevices.getUserMedia({ audio: true, video: false })
    .then(() => {
      try {
        recognition.start();
        console.log("Recognition started successfully");
      } catch (e) {
        console.error("Mic start failed:", e);
        setStatus("Error");
        alert("Failed to start microphone. Check permissions.");
      }
    })
    .catch((err) => {
      console.error("Microphone permission denied:", err);
      setStatus("Error");
      alert("Microphone permission denied. Please allow microphone access.");
    });
}

function stopMicListening() {
  if (recognition) {
    try {
      recognition.stop();
    } catch (e) {
      console.warn("Mic stop error:", e);
    }
  }
}

function addMessage(role, text, meta) {
  const wrap = document.createElement("div");
  wrap.className = `msg ${role}`;

  const r = document.createElement("div");
  r.className = "role";
  r.textContent = role;

  const b = document.createElement("div");
  b.className = "bubble";
  b.textContent = text;

  if (meta) {
    const s = document.createElement("small");
    s.className = "meta";
    s.textContent = meta;
    b.appendChild(s);
  }

  wrap.appendChild(r);
  wrap.appendChild(b);
  els.chat.appendChild(wrap);
  els.chat.scrollTop = els.chat.scrollHeight;
}

async function api(path, options = {}) {
  // Use Phi-3 enhanced endpoint for message processing
  if (path.includes("/message") && !path.includes("-phi3")) {
    path = path.replace("/message", "/message-phi3");
  }
  
  const url = `${API_BASE}${path}`;
  console.log(`API Call: ${path}`, options);
  
  try {
    const requestOptions = {
      headers: { "Content-Type": "application/json" },
      ...options,
    };
    
    console.log(`Full request:`, requestOptions);
    
    const response = await fetch(url, requestOptions);
    
    if (!response.ok) {
      throw new Error(`API error: ${response.status} - ${response.statusText}`);
    }
    
    const data = await response.json();
    console.log(`API Response:`, data);
    return data;
  } catch (error) {
    console.error(`API Error: ${error.message}`);
    throw error;
  }
}

function speak(text) {
  if (!("speechSynthesis" in window)) return;
  const u = new SpeechSynthesisUtterance(text);
  u.rate = 1;
  u.pitch = 1;
  u.volume = 1;
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(u);
}

function initSpeechRecognition() {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) return null;
  const r = new SR();
  r.lang = "en-US";
  r.interimResults = true;
  r.continuous = true;
  r.maxAlternatives = 3;
  return r;
}

async function startCall() {
  const phone = (els.phoneInput.value || "").trim();
  if (!phone) {
    alert("Please enter a phone number first");
    return;
  }
  
  try {
    console.log("Starting call with phone:", phone);
    
    // Backend doesn't use phone number in API, but we validate it
    const data = await api("/api/calls/start", { 
      method: "POST", 
      body: "{}"  // Backend expects empty body
    });
    
    callId = data.call_id;
    els.callId.textContent = `call_id: ${callId}`;
    els.endCallBtn.disabled = false;
    els.textInput.disabled = false;
    els.sendBtn.disabled = false;
    setStatus("In Call");
    resetInactivityTimer();
  
    isProcessing = false;
    lastUserSpeech = 0;
    console.log("Reset processing flags for new call");
    console.log("Call started with phone number:", phone);
    console.log("Call ID:", callId);

    addMessage("assistant", `Hi there! Thank you for calling from ${phone}. I'm your AI assistant. How can I assist you today—whether it's about our services, booking an appointment, or any questions?`);
    speak(`Hi there! Thank you for calling from ${phone}. I'm your AI assistant. How can I assist you today?`);

    startContinuousListening();
  } catch (e) {
    setStatus("Error");
    console.error("Failed to start call:", e);
    alert("Failed to start call. Please check your connection and try again.");
  }
}

function endCall() {
  clearInactivityTimer();
  stopMicListening();
  callId = null;
  els.callId.textContent = "";
  els.endCallBtn.disabled = true;
  els.textInput.disabled = true;
  els.sendBtn.disabled = true;
  setStatus("Idle");
}

async function testMicrophone() {
  console.log("Testing microphone access...");
  addMessage("system", "Testing microphone access...");
  
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    console.log("Microphone access granted");
    addMessage("system", "✅ Microphone access granted");
    
    const audioContext = new AudioContext();
    const analyser = audioContext.createAnalyser();
    const microphone = audioContext.createMediaStreamSource(stream);
    microphone.connect(analyser);
    
    analyser.fftSize = 256;
    const dataArray = new Uint8Array(analyser.frequencyBinCount);
    
    let audioDetected = false;
    const checkAudio = () => {
      analyser.getByteFrequencyData(dataArray);
      const average = dataArray.reduce((a, b) => a + b) / dataArray.length;
      
      if (average > 10 && !audioDetected) {
        audioDetected = true;
        console.log("Audio detected - microphone is working!");
        addMessage("system", "🔊 Audio detected - microphone is working!");
      }
    };
    
    let checks = 0;
    const interval = setInterval(() => {
      checkAudio();
      checks++;
      if (checks >= 5) {
        clearInterval(interval);
        stream.getTracks().forEach(track => track.stop());
        audioContext.close();
        
        if (!audioDetected) {
          console.log("Low audio levels - try speaking louder");
          addMessage("system", "🔇 Low audio levels detected. Try speaking louder or check microphone.");
        } else {
          console.log("Microphone test complete");
          addMessage("system", "✅ Microphone test complete");
        }
      }
    }, 1000);
    
  } catch (error) {
    console.error("Microphone test failed:", error);
    addMessage("system", `❌ Microphone test failed: ${error.message}`);
    
    if (error.name === 'NotAllowedError') {
      addMessage("system", "🔒 Please allow microphone access in your browser settings");
    } else if (error.name === 'NotFoundError') {
      addMessage("system", "🎤 No microphone found. Please connect a microphone.");
    }
  }
}

async function sendText(text) {
  if (!callId) return;
  const trimmed = (text || "").trim();
  if (!trimmed) return;

  resetInactivityTimer();
  addMessage("user", trimmed);
  els.textInput.value = "";

  setStatus("Thinking...");
  const resp = await api(`/api/calls/${callId}/message`, {
    method: "POST",
    body: JSON.stringify({ text: trimmed }),
  });

  const meta = `intent=${resp.intent} sentiment=${resp.sentiment} confidence=${resp.confidence.toFixed(3)} escalation=${resp.escalation}`;
  addMessage("assistant", resp.answer, meta);
  speak(resp.answer);
  setStatus("In Call");
}

els.startCallBtn.addEventListener("click", async () => {
  try {
    await startCall();
  } catch (e) {
    setStatus("Error");
    alert(String(e));
  }
});

els.endCallBtn.addEventListener("click", () => endCall());

els.sendBtn.addEventListener("click", async () => {
  try {
    await sendText(els.textInput.value);
  } catch (e) {
    setStatus("Error");
    alert(String(e));
  }
});

els.textInput.addEventListener("keydown", async (ev) => {
  if (ev.key === "Enter") {
    ev.preventDefault();
    try {
      await sendText(els.textInput.value);
    } catch (e) {
      setStatus("Error");
      alert(String(e));
    }
  }
});

els.kbSeedBtn.addEventListener("click", () => {
  els.kbSource.value = els.kbSource.value || "Refund Policy";
  els.kbText.value =
    els.kbText.value ||
    "Refunds are processed within 5–7 business days after the return is approved. If you paid by card, the credit will appear on your statement based on your bank's processing time.";
});

els.kbIngestBtn.addEventListener("click", async () => {
  try {
    const sourceName = (els.kbSource.value || "").trim();
    const text = (els.kbText.value || "").trim();
    if (!sourceName || !text) {
      alert("Provide source name and text.");
      return;
    }

    setStatus("Indexing...");
    const resp = await api("/api/knowledge/ingest/text", {
      method: "POST",
      body: JSON.stringify({ source_name: sourceName, text }),
    });

    setStatus("Idle");
    alert(`Indexed ${resp.chunks_indexed} chunks (source_id=${resp.source_id})`);
  } catch (e) {
    setStatus("Error");
    alert(String(e));
  }
});

els.dialBtn.addEventListener("click", async () => {
  const phone = (els.phoneInput.value || "").trim();
  if (!phone) {
    alert("Please enter a phone number");
    els.phoneInput.focus();
    return;
  }
  
  // Validate phone number format
  const phoneRegex = /^[\d\s\-\+\(\)]+$/;
  if (!phoneRegex.test(phone)) {
    alert("Please enter a valid phone number (digits, spaces, dashes, parentheses, and + allowed)");
    els.phoneInput.focus();
    return;
  }
  
  try {
    setStatus("Connecting...");
    els.dialBtn.disabled = true;
    els.dialBtn.innerHTML = '<span>🔄</span><span>Connecting...</span>';
    
    await startCall();
    
    // Reset button after successful connection
    els.dialBtn.disabled = false;
    els.dialBtn.innerHTML = '<span>📞</span><span>Dial & Start Call</span>';
  } catch (e) {
    setStatus("Error");
    console.error("Dial failed:", e);
    alert("Failed to dial number. Please check the number and try again.");
    
    // Reset button on error
    els.dialBtn.disabled = false;
    els.dialBtn.innerHTML = '<span>📞</span><span>Dial & Start Call</span>';
  }
});

els.testMicBtn.addEventListener("click", testMicrophone);

// Debug: Check if all elements are loaded
console.log('🔍 Debugging app initialization:');
console.log('Elements found:', {
  phoneInput: !!els.phoneInput,
  dialBtn: !!els.dialBtn,
  startCallBtn: !!els.startCallBtn,
  endCallBtn: !!els.endCallBtn,
  testMicBtn: !!els.testMicBtn,
  textInput: !!els.textInput,
  sendBtn: !!els.sendBtn,
  status: !!els.status,
  callId: !!els.callId,
  chat: !!els.chat,
  kbSource: !!els.kbSource,
  kbText: !!els.kbText,
  kbIngestBtn: !!els.kbIngestBtn,
  kbSeedBtn: !!els.kbSeedBtn
});

console.log('API Base:', API_BASE);
console.log('SpeechRecognition available:', !!(window.SpeechRecognition || window.webkitSpeechRecognition));
console.log('SpeechSynthesis available:', !!window.speechSynthesis);

// Test API connection
fetch(`${API_BASE}/api/health`)
  .then(response => response.json())
  .then(data => console.log('✅ API Health check:', data))
  .catch(error => console.error('❌ API Health check failed:', error));

}

// Initialize app when DOM is ready
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initializeApp);
} else {
  initializeApp();
}
