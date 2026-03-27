// SLBot Call Center JavaScript
class CallCenterDashboard {
    constructor() {
        this.activeCalls = [];
        this.agents = [];
        this.simGateways = [];
        this.ws = null;
        this.init();
    }

    init() {
        this.loadInitialData();
        this.setupWebSocket();
        this.setupEventListeners();
        this.startRealTimeUpdates();
    }

    async loadInitialData() {
        try {
            // Load analytics dashboard
            const analytics = await this.fetchAPI('/api/call-center/analytics/dashboard');
            this.updateStatistics(analytics);

            // Load voice agents
            const agents = await this.fetchAPI('/api/call-center/agents');
            this.agents = agents;
            this.updateAgentsDisplay();

            // Load SIM gateways
            const gateways = await this.fetchAPI('/api/call-center/sim-gateways');
            this.simGateways = gateways;
            this.updateGatewaysDisplay();

            // Load active calls
            const activeCalls = await this.fetchAPI('/api/call-center/calls/active');
            this.activeCalls = activeCalls;
            this.updateActiveCallsDisplay();

        } catch (error) {
            console.error('Failed to load initial data:', error);
            this.showError('Failed to load call center data');
        }
    }

    setupWebSocket() {
        try {
            const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
            const wsUrl = `${protocol}//${window.location.host}/api/call-center/ws/monitor`;
            
            this.ws = new WebSocket(wsUrl);
            
            this.ws.onopen = () => {
                console.log('WebSocket connected for real-time monitoring');
            };
            
            this.ws.onmessage = (event) => {
                const data = JSON.parse(event.data);
                this.handleRealTimeUpdate(data);
            };
            
            this.ws.onclose = () => {
                console.log('WebSocket disconnected, attempting to reconnect...');
                setTimeout(() => this.setupWebSocket(), 5000);
            };
            
            this.ws.onerror = (error) => {
                console.error('WebSocket error:', error);
            };
        } catch (error) {
            console.error('Failed to setup WebSocket:', error);
        }
    }

    setupEventListeners() {
        // Add event listeners for call controls
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && e.ctrlKey) {
                this.initiateCall();
            }
        });
    }

    async fetchAPI(endpoint, options = {}) {
        const response = await fetch(endpoint, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });
        
        if (!response.ok) {
            throw new Error(`API Error: ${response.status} ${response.statusText}`);
        }
        
        return await response.json();
    }

    async initiateCall() {
        const phoneNumber = document.getElementById('phoneNumber').value;
        const agentId = document.getElementById('agentSelect').value;
        const gatewayId = document.getElementById('simGateway').value;

        if (!phoneNumber) {
            this.showError('Please enter a phone number');
            return;
        }

        try {
            const callRequest = {
                phone_number: phoneNumber,
                agent_id: agentId,
                metadata: {
                    gateway_id: gatewayId,
                    initiated_at: new Date().toISOString(),
                    user_initiated: true
                }
            };

            const call = await this.fetchAPI('/api/call-center/calls/initiate', {
                method: 'POST',
                body: JSON.stringify(callRequest)
            });

            this.activeCalls.push(call);
            this.updateActiveCallsDisplay();
            this.showSuccess(`Call initiated to ${phoneNumber}`);
            
            // Clear phone number
            document.getElementById('phoneNumber').value = '';
            
        } catch (error) {
            console.error('Failed to initiate call:', error);
            this.showError('Failed to initiate call');
        }
    }

    async endAllCalls() {
        if (!confirm('Are you sure you want to end all active calls?')) {
            return;
        }

        try {
            // End all active calls
            for (const call of this.activeCalls) {
                if (call.status === 'connected') {
                    await this.fetchAPI(`/api/call-center/calls/${call.session_id}/end`, {
                        method: 'POST'
                    });
                }
            }
            
            this.showSuccess('All calls terminated');
        } catch (error) {
            console.error('Failed to end calls:', error);
            this.showError('Failed to end calls');
        }
    }

    async startBulkCalling() {
        const numbers = prompt('Enter phone numbers (comma separated):');
        if (!numbers) return;

        const phoneNumbers = numbers.split(',').map(n => n.trim()).filter(n => n);
        const agentId = document.getElementById('agentSelect').value;
        const gatewayId = document.getElementById('simGateway').value;

        if (phoneNumbers.length === 0) {
            this.showError('Please enter valid phone numbers');
            return;
        }

        try {
            const bulkCalls = phoneNumbers.map(phoneNumber => ({
                phone_number: phoneNumber,
                agent_id: agentId,
                metadata: {
                    gateway_id: gatewayId,
                    bulk_call: true,
                    initiated_at: new Date().toISOString()
                }
            }));

            const result = await this.fetchAPI('/api/call-center/bulk-calls', {
                method: 'POST',
                body: JSON.stringify(bulkCalls)
            });

            this.showSuccess(`Initiated ${result.initiated_calls} calls, ${result.failed_calls} failed`);
        } catch (error) {
            console.error('Failed to start bulk calling:', error);
            this.showError('Failed to start bulk calling');
        }
    }

    async startRecording() {
        if (this.activeCalls.length === 0) {
            this.showError('No active calls to record');
            return;
        }

        try {
            for (const call of this.activeCalls) {
                if (call.status === 'connected') {
                    await this.fetchAPI(`/api/call-center/calls/${call.session_id}/record`, {
                        method: 'POST'
                    });
                }
            }
            
            this.showSuccess('Recording started for all active calls');
        } catch (error) {
            console.error('Failed to start recording:', error);
            this.showError('Failed to start recording');
        }
    }

    handleRealTimeUpdate(data) {
        // Update statistics
        document.getElementById('activeCalls').textContent = data.active_calls;
        document.getElementById('queueLength').textContent = data.queue_length;

        // Update recent calls
        if (data.recent_calls && data.recent_calls.length > 0) {
            this.updateRecentCalls(data.recent_calls);
        }
    }

    updateStatistics(analytics) {
        document.getElementById('activeCalls').textContent = analytics.active_calls;
        document.getElementById('totalCalls').textContent = analytics.total_calls;
        document.getElementById('availableAgents').textContent = analytics.agents_count;
        document.getElementById('queueLength').textContent = analytics.queue_length;
        document.getElementById('avgDuration').textContent = this.formatDuration(analytics.average_call_duration);
        document.getElementById('successRate').textContent = `${Math.round(analytics.success_rate * 100)}%`;
    }

    updateActiveCallsDisplay() {
        const callsList = document.getElementById('activeCallsList');
        callsList.innerHTML = '';

        if (this.activeCalls.length === 0) {
            callsList.innerHTML = '<div style="color: #ffffff; text-align: center; padding: 20px;">No active calls</div>';
            return;
        }

        this.activeCalls.forEach(call => {
            const callItem = document.createElement('div');
            callItem.className = 'call-item';
            
            const callInfo = document.createElement('div');
            callInfo.className = 'call-info';
            callInfo.innerHTML = `
                <div><strong>${call.phone_number}</strong></div>
                <div>Agent: ${call.agent_id}</div>
                <div>Duration: ${this.formatDuration(call.duration || 0)}</div>
            `;
            
            const callStatus = document.createElement('div');
            callStatus.className = `call-status ${call.status}`;
            callStatus.textContent = call.status.toUpperCase();
            
            callItem.appendChild(callInfo);
            callItem.appendChild(callStatus);
            callsList.appendChild(callItem);
        });
    }

    updateAgentsDisplay() {
        const agentsGrid = document.getElementById('agentsGrid');
        agentsGrid.innerHTML = '';

        this.agents.forEach(agent => {
            const agentCard = document.createElement('div');
            agentCard.className = 'agent-card';
            
            const agentName = document.createElement('div');
            agentName.className = 'agent-name';
            agentName.textContent = agent.name;
            
            const agentStatus = document.createElement('div');
            agentStatus.className = `agent-status ${agent.is_active ? 'online' : 'offline'}`;
            agentStatus.textContent = agent.is_active ? 'Online' : 'Offline';
            
            agentCard.appendChild(agentName);
            agentCard.appendChild(agentStatus);
            agentsGrid.appendChild(agentCard);
        });
    }

    updateGatewaysDisplay() {
        const gatewaysContainer = document.getElementById('simGateways');
        gatewaysContainer.innerHTML = '';

        this.simGateways.forEach(gateway => {
            const gatewayCard = document.createElement('div');
            gatewayCard.className = 'gateway-card';
            
            gatewayCard.innerHTML = `
                <div class="gateway-name">${gateway.name}</div>
                <div class="gateway-info">Status: ${gateway.is_active ? 'Active' : 'Inactive'}</div>
                <div class="gateway-info">SIM Slots: ${gateway.sim_slots} Active</div>
                <div class="gateway-info">Numbers: ${gateway.phone_numbers.join(', ')}</div>
            `;
            
            gatewaysContainer.appendChild(gatewayCard);
        });
    }

    updateRecentCalls(recentCalls) {
        // Update active calls with recent call data
        recentCalls.forEach(callData => {
            const existingCall = this.activeCalls.find(c => c.session_id === callData.session_id);
            if (existingCall) {
                Object.assign(existingCall, callData);
            } else {
                this.activeCalls.push(callData);
            }
        });
        
        this.updateActiveCallsDisplay();
    }

    formatDuration(seconds) {
        if (!seconds) return '0:00';
        
        const minutes = Math.floor(seconds / 60);
        const remainingSeconds = seconds % 60;
        return `${minutes}:${remainingSeconds.toString().padStart(2, '0')}`;
    }

    showSuccess(message) {
        this.showNotification(message, 'success');
    }

    showError(message) {
        this.showNotification(message, 'error');
    }

    showNotification(message, type) {
        // Create notification element
        const notification = document.createElement('div');
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 15px 20px;
            border-radius: 10px;
            color: white;
            font-weight: 600;
            z-index: 1000;
            transform: translateX(100%);
            transition: transform 0.3s ease;
            ${type === 'success' 
                ? 'background: linear-gradient(135deg, #00d4aa 0%, #00b894 100%);' 
                : 'background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);'
            }
        `;
        notification.textContent = message;
        
        document.body.appendChild(notification);
        
        // Animate in
        setTimeout(() => {
            notification.style.transform = 'translateX(0)';
        }, 100);
        
        // Remove after 3 seconds
        setTimeout(() => {
            notification.style.transform = 'translateX(100%)';
            setTimeout(() => {
                document.body.removeChild(notification);
            }, 300);
        }, 3000);
    }

    startRealTimeUpdates() {
        // Update statistics every 5 seconds
        setInterval(async () => {
            try {
                const analytics = await this.fetchAPI('/api/call-center/analytics/dashboard');
                this.updateStatistics(analytics);
            } catch (error) {
                console.error('Failed to update statistics:', error);
            }
        }, 5000);
    }
}

// Global functions for button onclick handlers
let callCenter;

function initiateCall() {
    callCenter.initiateCall();
}

function endAllCalls() {
    callCenter.endAllCalls();
}

function startBulkCalling() {
    callCenter.startBulkCalling();
}

function startRecording() {
    callCenter.startRecording();
}

// Initialize dashboard when page loads
document.addEventListener('DOMContentLoaded', () => {
    callCenter = new CallCenterDashboard();
});

// Keyboard shortcuts
document.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'd') {
        e.preventDefault();
        initiateCall();
    }
    if (e.ctrlKey && e.key === 'e') {
        e.preventDefault();
        endAllCalls();
    }
    if (e.ctrlKey && e.key === 'b') {
        e.preventDefault();
        startBulkCalling();
    }
    if (e.ctrlKey && e.key === 'r') {
        e.preventDefault();
        startRecording();
    }
});
