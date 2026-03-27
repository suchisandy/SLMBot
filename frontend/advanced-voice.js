// Advanced Voice Features - Retell.ai Inspired
class AdvancedVoiceFeatures {
    constructor() {
        this.recognition = null;
        this.synthesis = window.speechSynthesis;
        this.voiceAnalytics = {
            sentiment: 'neutral',
            confidence: 0,
            speakingRate: 0,
            pitch: 0,
            volume: 0
        };
        this.isListening = false;
        this.isProcessing = false;
        this.conversationContext = [];
        this.agentPersonality = 'professional';
        this.voiceSettings = {
            rate: 1.0,
            pitch: 1.0,
            volume: 1.0,
            voice: null
        };
        this.init();
    }

    init() {
        this.setupVoiceRecognition();
        this.loadVoiceSettings();
        this.setupVoiceAnalytics();
    }

    setupVoiceRecognition() {
        if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
            const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
            this.recognition = new SpeechRecognition();
            
            this.recognition.continuous = true;
            this.recognition.interimResults = true;
            this.recognition.lang = 'en-US';
            
            this.recognition.onstart = () => {
                this.isListening = true;
                this.updateVoiceIndicator(true);
                console.log('🎤 Voice recognition started');
            };
            
            this.recognition.onresult = (event) => {
                let finalTranscript = '';
                let interimTranscript = '';
                
                for (let i = event.resultIndex; i < event.results.length; i++) {
                    const transcript = event.results[i][0].transcript;
                    if (event.results[i].isFinal) {
                        finalTranscript += transcript;
                    } else {
                        interimTranscript += transcript;
                    }
                }
                
                if (finalTranscript) {
                    this.processVoiceInput(finalTranscript);
                }
                
                // Update interim display
                this.updateInterimTranscript(interimTranscript);
                
                // Analyze voice characteristics
                this.analyzeVoiceCharacteristics(event);
            };
            
            this.recognition.onerror = (event) => {
                console.error('Speech recognition error:', event.error);
                this.handleVoiceError(event.error);
            };
            
            this.recognition.onend = () => {
                this.isListening = false;
                this.updateVoiceIndicator(false);
                console.log('🎤 Voice recognition ended');
            };
        }
    }

    setupVoiceAnalytics() {
        // Initialize voice analytics tracking
        this.analyticsTracker = {
            startTime: null,
            wordsPerMinute: 0,
            pauseCount: 0,
            fillerWords: ['um', 'uh', 'like', 'you know'],
            sentimentHistory: [],
            confidenceHistory: []
        };
    }

    analyzeVoiceCharacteristics(event) {
        if (event.results && event.results[0] && event.results[0][0]) {
            const result = event.results[0][0];
            
            // Update confidence
            this.voiceAnalytics.confidence = result.confidence;
            
            // Track speaking rate (simplified)
            const currentTime = Date.now();
            if (this.analyticsTracker.startTime) {
                const timeDiff = (currentTime - this.analyticsTracker.startTime) / 1000;
                const words = result.transcript.split(' ').length;
                this.analyticsTracker.wordsPerMinute = (words / timeDiff) * 60;
            }
            this.analyticsTracker.startTime = currentTime;
            
            // Detect sentiment (simplified keyword-based)
            const sentiment = this.detectSentiment(result.transcript);
            this.voiceAnalytics.sentiment = sentiment;
            this.analyticsTracker.sentimentHistory.push(sentiment);
            
            // Update UI with analytics
            this.updateVoiceAnalyticsDisplay();
        }
    }

    detectSentiment(text) {
        const positiveWords = ['good', 'great', 'excellent', 'happy', 'love', 'perfect', 'wonderful'];
        const negativeWords = ['bad', 'terrible', 'hate', 'awful', 'horrible', 'worst', 'angry'];
        
        const lowerText = text.toLowerCase();
        
        if (positiveWords.some(word => lowerText.includes(word))) {
            return 'positive';
        } else if (negativeWords.some(word => lowerText.includes(word))) {
            return 'negative';
        }
        
        return 'neutral';
    }

    updateVoiceAnalyticsDisplay() {
        // Update voice analytics in the UI
        const analyticsElement = document.getElementById('voiceAnalytics');
        if (analyticsElement) {
            analyticsElement.innerHTML = `
                <div class="voice-analytics">
                    <div class="analytics-item">
                        <span>Confidence:</span>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: ${this.voiceAnalytics.confidence * 100}%"></div>
                        </div>
                        <span>${Math.round(this.voiceAnalytics.confidence * 100)}%</span>
                    </div>
                    <div class="analytics-item">
                        <span>Sentiment:</span>
                        <span class="sentiment-badge sentiment-${this.voiceAnalytics.sentiment}">${this.voiceAnalytics.sentiment}</span>
                    </div>
                    <div class="analytics-item">
                        <span>Speaking Rate:</span>
                        <span>${Math.round(this.analyticsTracker.wordsPerMinute)} WPM</span>
                    </div>
                </div>
            `;
        }
    }

    processVoiceInput(text) {
        if (this.isProcessing) return;
        
        this.isProcessing = true;
        
        // Add to conversation context
        this.conversationContext.push({
            role: 'user',
            text: text,
            timestamp: new Date(),
            analytics: { ...this.voiceAnalytics }
        });
        
        // Process with enhanced context
        this.processWithContext(text);
    }

    async processWithContext(text) {
        try {
            // Get context-aware response
            const response = await this.getContextAwareResponse(text);
            
            // Add response to conversation
            this.conversationContext.push({
                role: 'assistant',
                text: response,
                timestamp: new Date()
            });
            
            // Speak response with advanced voice settings
            this.speakWithPersonality(response);
            
            // Update conversation display
            this.updateConversationDisplay();
            
        } catch (error) {
            console.error('Error processing voice input:', error);
        } finally {
            this.isProcessing = false;
        }
    }

    async getContextAwareResponse(text) {
        // Simulate context-aware response generation
        const contextSummary = this.getConversationContext();
        
        // Check for appointment booking intent
        if (text.toLowerCase().includes('book') || text.toLowerCase().includes('appointment')) {
            return this.generateAppointmentResponse(text);
        }
        
        // Check for sentiment-based responses
        if (this.voiceAnalytics.sentiment === 'negative') {
            return "I understand you might be feeling frustrated. Let me help you resolve this issue. Could you tell me more about what's concerning you?";
        }
        
        // Generate contextual response
        return this.generateContextualResponse(text, contextSummary);
    }

    generateAppointmentResponse(text) {
        const responses = [
            "I'd be happy to help you book an appointment! You can call us at 555-0123 or use our online booking system. We're available Monday through Friday from 9 AM to 6 PM. What type of service are you interested in?",
            "Great! I can help you schedule an appointment. Our team is ready to assist you. Would you prefer a morning or afternoon slot?",
            "Absolutely! Let me help you find the perfect time for your appointment. What day works best for you?"
        ];
        
        return responses[Math.floor(Math.random() * responses.length)];
    }

    generateContextualResponse(text, context) {
        // Enhanced response generation based on context
        if (context.previousTopics && context.previousTopics.includes('appointment')) {
            return "Following up on our appointment discussion, is there anything specific you'd like to know about our services?";
        }
        
        // Default contextual responses
        const responses = [
            "Based on our conversation, I can help you with that. Let me provide you with the information you need.",
            "I understand what you're looking for. Based on the context of our conversation, here's what I can tell you...",
            "That's a great question! Considering what we've been discussing, let me give you a comprehensive answer."
        ];
        
        return responses[Math.floor(Math.random() * responses.length)];
    }

    getConversationContext() {
        const recentMessages = this.conversationContext.slice(-5);
        const topics = recentMessages.map(msg => 
            msg.text.toLowerCase().split(' ').find(word => 
                ['appointment', 'service', 'price', 'hours', 'booking'].includes(word)
            )
        ).filter(Boolean);
        
        return {
            messageCount: this.conversationContext.length,
            recentMessages: recentMessages,
            previousTopics: [...new Set(topics)],
            sentiment: this.voiceAnalytics.sentiment,
            confidence: this.voiceAnalytics.confidence
        };
    }

    speakWithPersonality(text) {
        if (!this.synthesis) return;
        
        // Cancel any ongoing speech
        this.synthesis.cancel();
        
        const utterance = new SpeechSynthesisUtterance(text);
        
        // Apply personality-based voice settings
        utterance.rate = this.voiceSettings.rate;
        utterance.pitch = this.voiceSettings.pitch;
        utterance.volume = this.voiceSettings.volume;
        
        // Select voice based on personality
        if (this.voiceSettings.voice) {
            utterance.voice = this.voiceSettings.voice;
        } else {
            // Select default voice
            const voices = this.synthesis.getVoices();
            const preferredVoice = voices.find(voice => 
                voice.lang === 'en-US' && voice.name.includes('Female')
            ) || voices[0];
            utterance.voice = preferredVoice;
        }
        
        // Add personality-based modifications
        if (this.agentPersonality === 'friendly') {
            utterance.pitch = 1.1;
            utterance.rate = 0.95;
        } else if (this.agentPersonality === 'professional') {
            utterance.pitch = 1.0;
            utterance.rate = 1.0;
        } else if (this.agentPersonality === 'energetic') {
            utterance.pitch = 1.2;
            utterance.rate = 1.1;
        }
        
        utterance.onstart = () => {
            this.updateSpeakingIndicator(true);
        };
        
        utterance.onend = () => {
            this.updateSpeakingIndicator(false);
        };
        
        this.synthesis.speak(utterance);
    }

    updateVoiceIndicator(isListening) {
        const indicator = document.getElementById('voiceIndicator');
        if (indicator) {
            if (isListening) {
                indicator.classList.remove('inactive');
                indicator.classList.add('listening');
            } else {
                indicator.classList.add('inactive');
                indicator.classList.remove('listening');
            }
        }
    }

    updateSpeakingIndicator(isSpeaking) {
        const indicator = document.getElementById('speakingIndicator');
        if (indicator) {
            if (isSpeaking) {
                indicator.style.display = 'inline-block';
                indicator.classList.add('speaking');
            } else {
                indicator.style.display = 'none';
                indicator.classList.remove('speaking');
            }
        }
    }

    updateInterimTranscript(text) {
        const interimElement = document.getElementById('interimTranscript');
        if (interimElement) {
            interimElement.textContent = text;
        }
    }

    updateConversationDisplay() {
        const chatContainer = document.getElementById('chat');
        if (chatContainer) {
            const lastMessage = this.conversationContext[this.conversationContext.length - 1];
            if (lastMessage) {
                const messageElement = document.createElement('div');
                messageElement.className = `msg ${lastMessage.role}`;
                messageElement.innerHTML = `
                    <div class="role">${lastMessage.role}</div>
                    <div class="bubble">${lastMessage.text}</div>
                    <small class="meta">${new Date(lastMessage.timestamp).toLocaleTimeString()}</small>
                `;
                chatContainer.appendChild(messageElement);
                chatContainer.scrollTop = chatContainer.scrollHeight;
            }
        }
    }

    handleVoiceError(error) {
        console.error('Voice recognition error:', error);
        
        let errorMessage = 'Voice recognition error';
        switch(error) {
            case 'no-speech':
                errorMessage = 'No speech detected. Please try again.';
                break;
            case 'audio-capture':
                errorMessage = 'Microphone not available. Please check your permissions.';
                break;
            case 'not-allowed':
                errorMessage = 'Microphone permission denied. Please allow microphone access.';
                break;
            case 'network':
                errorMessage = 'Network error. Please check your connection.';
                break;
        }
        
        this.showError(errorMessage);
    }

    showError(message) {
        const errorElement = document.getElementById('errorMessage');
        if (errorElement) {
            errorElement.textContent = message;
            errorElement.style.display = 'block';
            setTimeout(() => {
                errorElement.style.display = 'none';
            }, 5000);
        }
    }

    startListening() {
        if (this.recognition && !this.isListening) {
            this.recognition.start();
        }
    }

    stopListening() {
        if (this.recognition && this.isListening) {
            this.recognition.stop();
        }
    }

    loadVoiceSettings() {
        // Load saved voice settings
        const saved = localStorage.getItem('slmbot_voice_settings');
        if (saved) {
            this.voiceSettings = { ...this.voiceSettings, ...JSON.parse(saved) };
        }
        
        // Load agent personality
        const personality = localStorage.getItem('slmbot_agent_personality');
        if (personality) {
            this.agentPersonality = personality;
        }
    }

    saveVoiceSettings() {
        localStorage.setItem('slmbot_voice_settings', JSON.stringify(this.voiceSettings));
        localStorage.setItem('slmbot_agent_personality', this.agentPersonality);
    }

    setAgentPersonality(personality) {
        this.agentPersonality = personality;
        this.saveVoiceSettings();
    }

    updateVoiceSettings(settings) {
        this.voiceSettings = { ...this.voiceSettings, ...settings };
        this.saveVoiceSettings();
    }

    getVoiceAnalytics() {
        return {
            current: this.voiceAnalytics,
            history: this.analyticsTracker,
            conversation: this.getConversationContext()
        };
    }
}

// Initialize advanced voice features
const advancedVoice = new AdvancedVoiceFeatures();

// Export for use in main application
window.advancedVoice = advancedVoice;
