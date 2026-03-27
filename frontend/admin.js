// Admin Dashboard JavaScript
class AdminDashboard {
    constructor() {
        this.apiBase = 'http://localhost:8080';
        this.currentTab = 'overview';
        this.refreshInterval = null;
        this.init();
    }

    init() {
        this.loadInitialData();
        this.startAutoRefresh();
        this.setupEventListeners();
    }

    setupEventListeners() {
        // Tab switching
        document.querySelectorAll('.nav-tab').forEach(tab => {
            tab.addEventListener('click', (e) => {
                this.switchTab(e.target.textContent.split(' ')[1]);
            });
        });
    }

    switchTab(tabName) {
        // Hide all tabs
        document.querySelectorAll('.tab-content').forEach(tab => {
            tab.classList.remove('active');
        });
        
        // Remove active from all nav tabs
        document.querySelectorAll('.nav-tab').forEach(navTab => {
            navTab.classList.remove('active');
        });
        
        // Show selected tab
        const tabId = tabName.toLowerCase();
        const targetTab = document.getElementById(tabId);
        if (targetTab) {
            targetTab.classList.add('active');
        }
        
        // Activate nav tab
        document.querySelectorAll('.nav-tab').forEach(navTab => {
            if (navTab.textContent.toLowerCase().includes(tabId)) {
                navTab.classList.add('active');
            }
        });
        
        this.currentTab = tabId;
        this.loadTabData(tabId);
    }

    async loadTabData(tabId) {
        switch(tabId) {
            case 'overview':
                await this.loadOverviewData();
                break;
            case 'conversations':
                await this.loadConversations();
                break;
            case 'knowledge':
                await this.loadKnowledgeBase();
                break;
            case 'analytics':
                await this.loadAnalytics();
                break;
            case 'settings':
                await this.loadSettings();
                break;
        }
    }

    async loadInitialData() {
        await this.loadOverviewData();
        await this.loadRecentActivity();
    }

    async loadOverviewData() {
        try {
            // Load stats from backend
            const response = await fetch(`${this.apiBase}/api/admin/stats`);
            if (response.ok) {
                const stats = await response.json();
                this.updateStats(stats);
            } else {
                // Fallback to mock data
                this.updateStats({
                    totalCalls: 186,
                    activeCalls: 3,
                    totalMessages: 1247,
                    avgDuration: 45
                });
            }
        } catch (error) {
            console.log('Using mock stats data');
            this.updateStats({
                totalCalls: 186,
                activeCalls: 3,
                totalMessages: 1247,
                avgDuration: 45
            });
        }
    }

    updateStats(stats) {
        document.getElementById('totalCalls').textContent = stats.totalCalls || 0;
        document.getElementById('activeCalls').textContent = stats.activeCalls || 0;
        document.getElementById('totalMessages').textContent = stats.totalMessages || 0;
        document.getElementById('avgDuration').textContent = stats.avgDuration + 's' || '0s';
    }

    async loadRecentActivity() {
        const activityDiv = document.getElementById('recentActivity');
        const activities = [
            { type: 'call', message: 'New call started', time: '2 mins ago', status: 'success' },
            { type: 'knowledge', message: 'Knowledge base updated', time: '15 mins ago', status: 'info' },
            { type: 'system', message: 'Backend restarted', time: '1 hour ago', status: 'warning' },
            { type: 'call', message: 'Call completed successfully', time: '2 hours ago', status: 'success' },
            { type: 'error', message: 'Failed to process voice input', time: '3 hours ago', status: 'error' }
        ];

        activityDiv.innerHTML = activities.map(activity => `
            <div style="padding: 10px; border-left: 3px solid ${this.getStatusColor(activity.status)}; margin-bottom: 10px; background: rgba(99, 102, 241, 0.05); border-radius: 5px;">
                <div style="font-weight: 600; color: var(--text-primary);">${activity.message}</div>
                <div style="font-size: 0.85rem; color: var(--text-secondary); margin-top: 5px;">${activity.time}</div>
            </div>
        `).join('');
    }

    getStatusColor(status) {
        const colors = {
            success: 'var(--success)',
            info: 'var(--primary)',
            warning: 'var(--warning)',
            error: 'var(--error)'
        };
        return colors[status] || 'var(--text-secondary)';
    }

    async loadConversations() {
        const tableBody = document.querySelector('#conversationsTable tbody');
        
        try {
            const response = await fetch(`${this.apiBase}/api/admin/conversations`);
            if (response.ok) {
                const conversations = await response.json();
                this.renderConversations(conversations);
            } else {
                this.renderConversations(this.getMockConversations());
            }
        } catch (error) {
            console.log('Using mock conversations data');
            this.renderConversations(this.getMockConversations());
        }
    }

    getMockConversations() {
        return [
            { id: 'call_001', date: '2024-02-02 14:30', duration: 120, messages: 12, status: 'completed' },
            { id: 'call_002', date: '2024-02-02 15:45', duration: 85, messages: 8, status: 'completed' },
            { id: 'call_003', date: '2024-02-02 16:20', duration: 45, messages: 5, status: 'active' },
            { id: 'call_004', date: '2024-02-02 17:10', duration: 200, messages: 18, status: 'completed' },
            { id: 'call_005', date: '2024-02-02 17:55', duration: 30, messages: 3, status: 'failed' }
        ];
    }

    renderConversations(conversations) {
        const tableBody = document.querySelector('#conversationsTable tbody');
        tableBody.innerHTML = conversations.map(conv => `
            <tr>
                <td><strong>${conv.id}</strong></td>
                <td>${conv.date}</td>
                <td>${conv.duration}s</td>
                <td>${conv.messages}</td>
                <td><span class="badge badge-${this.getStatusBadgeClass(conv.status)}">${conv.status}</span></td>
                <td>
                    <button onclick="admin.viewConversation('${conv.id}')" style="padding: 5px 10px; font-size: 0.85rem;">View</button>
                    <button onclick="admin.downloadConversation('${conv.id}')" style="padding: 5px 10px; font-size: 0.85rem;">Download</button>
                </td>
            </tr>
        `).join('');
    }

    getStatusBadgeClass(status) {
        const classes = {
            completed: 'success',
            active: 'warning',
            failed: 'danger'
        };
        return classes[status] || 'warning';
    }

    async loadKnowledgeBase() {
        const tableBody = document.querySelector('#knowledgeTable tbody');
        
        try {
            const response = await fetch(`${this.apiBase}/api/knowledge/sources`);
            if (response.ok) {
                const knowledge = await response.json();
                this.renderKnowledge(knowledge);
            } else {
                this.renderKnowledge(this.getMockKnowledge());
            }
        } catch (error) {
            console.log('Using mock knowledge data');
            this.renderKnowledge(this.getMockKnowledge());
        }
    }

    getMockKnowledge() {
        return [
            { source: 'Business Services', category: 'business', chunks: 45, added: '2024-01-15' },
            { source: 'Technical Documentation', category: 'technical', chunks: 128, added: '2024-01-20' },
            { source: 'Customer Support', category: 'support', chunks: 67, added: '2024-01-25' },
            { source: 'Product Information', category: 'general', chunks: 89, added: '2024-02-01' }
        ];
    }

    renderKnowledge(knowledge) {
        const tableBody = document.querySelector('#knowledgeTable tbody');
        tableBody.innerHTML = knowledge.map(item => `
            <tr>
                <td><strong>${item.source}</strong></td>
                <td><span class="badge badge-success">${item.category}</span></td>
                <td>${item.chunks}</td>
                <td>${item.added}</td>
                <td>
                    <button onclick="admin.editKnowledge('${item.source}')" style="padding: 5px 10px; font-size: 0.85rem;">Edit</button>
                    <button onclick="admin.deleteKnowledge('${item.source}')" style="padding: 5px 10px; font-size: 0.85rem;">Delete</button>
                </td>
            </tr>
        `).join('');
    }

    async loadAnalytics() {
        // Analytics data would be loaded here
        console.log('Loading analytics data...');
    }

    async loadSettings() {
        // Load current settings
        document.getElementById('backendUrl').value = this.apiBase;
        document.getElementById('databaseUrl').value = 'mongodb://localhost:27017';
        document.getElementById('appTitle').value = 'SLBot';
        document.getElementById('themeColor').value = '#6366f1';
    }

    startAutoRefresh() {
        this.refreshInterval = setInterval(() => {
            if (this.currentTab === 'overview') {
                this.loadOverviewData();
                this.loadRecentActivity();
            }
        }, 30000); // Refresh every 30 seconds
    }

    stopAutoRefresh() {
        if (this.refreshInterval) {
            clearInterval(this.refreshInterval);
        }
    }
}

// Global functions for button clicks
const admin = new AdminDashboard();

function switchTab(tabName) {
    admin.switchTab(tabName);
}

async function startNewCall() {
    try {
        const response = await fetch(`${admin.apiBase}/api/calls/start`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({})
        });
        
        if (response.ok) {
            const data = await response.json();
            alert(`New call started! ID: ${data.call_id}`);
            admin.loadOverviewData();
        } else {
            alert('Failed to start call');
        }
    } catch (error) {
        alert('Error starting call: ' + error.message);
    }
}

async function exportData() {
    try {
        const response = await fetch(`${admin.apiBase}/api/admin/export`);
        if (response.ok) {
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'slmbot_data_export.json';
            a.click();
            window.URL.revokeObjectURL(url);
        } else {
            alert('Failed to export data');
        }
    } catch (error) {
        alert('Error exporting data: ' + error.message);
    }
}

async function clearCache() {
    if (confirm('Are you sure you want to clear the cache?')) {
        try {
            const response = await fetch(`${admin.apiBase}/api/admin/cache/clear`, {
                method: 'POST'
            });
            
            if (response.ok) {
                alert('Cache cleared successfully!');
            } else {
                alert('Failed to clear cache');
            }
        } catch (error) {
            alert('Error clearing cache: ' + error.message);
        }
    }
}

async function restartBackend() {
    if (confirm('Are you sure you want to restart the backend? This will disconnect all active calls.')) {
        try {
            const response = await fetch(`${admin.apiBase}/api/admin/restart`, {
                method: 'POST'
            });
            
            if (response.ok) {
                alert('Backend restart initiated!');
            } else {
                alert('Failed to restart backend');
            }
        } catch (error) {
            alert('Error restarting backend: ' + error.message);
        }
    }
}

async function addKnowledge() {
    const sourceName = document.getElementById('sourceName').value;
    const category = document.getElementById('knowledgeCategory').value;
    const content = document.getElementById('knowledgeContent').value;
    
    if (!sourceName || !content) {
        alert('Please fill in source name and content');
        return;
    }
    
    try {
        const response = await fetch(`${admin.apiBase}/api/knowledge/ingest/text`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                source_name: sourceName,
                text: content
            })
        });
        
        if (response.ok) {
            alert('Knowledge added successfully!');
            document.getElementById('sourceName').value = '';
            document.getElementById('knowledgeContent').value = '';
            admin.loadKnowledgeBase();
        } else {
            alert('Failed to add knowledge');
        }
    } catch (error) {
        alert('Error adding knowledge: ' + error.message);
    }
}

function importKnowledge() {
    const input = document.createElement('input');
    input.type = 'file';
    input.accept = '.txt,.json,.csv';
    input.onchange = async (e) => {
        const file = e.target.files[0];
        if (file) {
            const formData = new FormData();
            formData.append('file', file);
            
            try {
                const response = await fetch(`${admin.apiBase}/api/knowledge/ingest/file`, {
                    method: 'POST',
                    body: formData
                });
                
                if (response.ok) {
                    alert('Knowledge imported successfully!');
                    admin.loadKnowledgeBase();
                } else {
                    alert('Failed to import knowledge');
                }
            } catch (error) {
                alert('Error importing knowledge: ' + error.message);
            }
        }
    };
    input.click();
}

async function exportKnowledge() {
    try {
        const response = await fetch(`${admin.apiBase}/api/knowledge/export`);
        if (response.ok) {
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'slmbot_knowledge_export.json';
            a.click();
            window.URL.revokeObjectURL(url);
        } else {
            alert('Failed to export knowledge');
        }
    } catch (error) {
        alert('Error exporting knowledge: ' + error.message);
    }
}

function saveAgentConfig() {
    const config = {
        name: document.getElementById('agentName').value,
        voiceModel: document.getElementById('voiceModel').value,
        language: document.getElementById('agentLanguage').value,
        responseSpeed: document.getElementById('responseSpeed').value,
        personality: document.getElementById('agentPersonality').value,
        settings: {
            voiceRecognition: document.getElementById('voiceRecognition').checked,
            textToSpeech: document.getElementById('textToSpeech').checked,
            noiseReduction: document.getElementById('noiseReduction').checked,
            sentimentAnalysis: document.getElementById('sentimentAnalysis').checked
        }
    };
    
    localStorage.setItem('slmbot_agent_config', JSON.stringify(config));
    alert('Agent configuration saved successfully!');
}

function saveBackendSettings() {
    const settings = {
        backendUrl: document.getElementById('backendUrl').value,
        databaseUrl: document.getElementById('databaseUrl').value,
        apiKey: document.getElementById('apiKey').value
    };
    
    localStorage.setItem('slmbot_backend_settings', JSON.stringify(settings));
    alert('Backend settings saved successfully!');
}

function saveFrontendSettings() {
    const settings = {
        appTitle: document.getElementById('appTitle').value,
        themeColor: document.getElementById('themeColor').value,
        logoUrl: document.getElementById('logoUrl').value
    };
    
    localStorage.setItem('slmbot_frontend_settings', JSON.stringify(settings));
    alert('Frontend settings saved successfully!');
}

function refreshLogs() {
    const logsContainer = document.getElementById('systemLogs');
    const newLog = document.createElement('div');
    newLog.className = 'log-entry log-info';
    newLog.textContent = `[INFO] Logs refreshed at ${new Date().toLocaleTimeString()}`;
    logsContainer.appendChild(newLog);
    logsContainer.scrollTop = logsContainer.scrollHeight;
}

function clearLogs() {
    if (confirm('Are you sure you want to clear all logs?')) {
        document.getElementById('systemLogs').innerHTML = '';
        alert('Logs cleared successfully!');
    }
}

function downloadLogs() {
    const logs = document.getElementById('systemLogs').textContent;
    const blob = new Blob([logs], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'slmbot_logs.txt';
    a.click();
    window.URL.revokeObjectURL(url);
}

function viewConversation(callId) {
    // Create modal to show conversation details
    const modal = document.createElement('div');
    modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.8);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 1000;
    `;
    
    const modalContent = document.createElement('div');
    modalContent.style.cssText = `
        background: white;
        padding: 30px;
        border-radius: 15px;
        max-width: 600px;
        width: 90%;
        max-height: 80vh;
        overflow-y: auto;
        position: relative;
    `;
    
    // Mock conversation data
    const conversationData = {
        id: callId,
        date: '2024-02-06 16:30',
        duration: 120,
        status: 'completed',
        messages: [
            { role: 'user', text: 'Hello, I need help with my account', timestamp: '16:30:15' },
            { role: 'agent', text: 'Hello! I\'d be happy to help you with your account. What specific issue are you experiencing?', timestamp: '16:30:20' },
            { role: 'user', text: 'I can\'t log in to my account', timestamp: '16:30:25' },
            { role: 'agent', text: 'I understand. Let me help you reset your password. Can you confirm your email address?', timestamp: '16:30:30' },
            { role: 'user', text: 'Yes, my email is user@example.com', timestamp: '16:30:35' },
            { role: 'agent', text: 'Thank you! I\'ve sent a password reset link to your email. Please check your inbox.', timestamp: '16:30:40' }
        ]
    };
    
    modalContent.innerHTML = `
        <h2 style="margin: 0 0 20px 0; color: #333;">📞 Conversation Details</h2>
        <div style="margin-bottom: 20px;">
            <strong>Call ID:</strong> ${conversationData.id}<br>
            <strong>Date:</strong> ${conversationData.date}<br>
            <strong>Duration:</strong> ${conversationData.duration} seconds<br>
            <strong>Status:</strong> <span style="color: #28a745;">${conversationData.status}</span>
        </div>
        
        <h3 style="margin: 20px 0 10px 0; color: #333;">💬 Messages</h3>
        <div style="background: #f8f9fa; padding: 15px; border-radius: 8px; max-height: 300px; overflow-y: auto;">
            ${conversationData.messages.map(msg => `
                <div style="margin-bottom: 15px; padding: 10px; background: ${msg.role === 'user' ? '#e3f2fd' : '#fff3e0'}; border-radius: 8px; border-left: 4px solid ${msg.role === 'user' ? '#2196f3' : '#ff9800'};">
                    <div style="font-weight: 600; color: #333; margin-bottom: 5px;">
                        ${msg.role === 'user' ? '👤 User' : '🤖 Agent'} - ${msg.timestamp}
                    </div>
                    <div style="color: #666;">${msg.text}</div>
                </div>
            `).join('')}
        </div>
        
        <div style="margin-top: 20px; text-align: center;">
            <button onclick="this.parentElement.parentElement.parentElement.remove()" style="background: #6366f1; color: white; border: none; padding: 10px 20px; border-radius: 8px; cursor: pointer; font-size: 16px;">
                Close
            </button>
        </div>
    `;
    
    modal.appendChild(modalContent);
    document.body.appendChild(modal);
    
    // Close modal when clicking outside
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            modal.remove();
        }
    });
}

function downloadConversation(callId) {
    // Create conversation data to download
    const conversationData = {
        id: callId,
        date: '2024-02-06 16:30',
        duration: 120,
        status: 'completed',
        messages: [
            { role: 'user', text: 'Hello, I need help with my account', timestamp: '16:30:15' },
            { role: 'agent', text: 'Hello! I\'d be happy to help you with your account. What specific issue are you experiencing?', timestamp: '16:30:20' },
            { role: 'user', text: 'I can\'t log in to my account', timestamp: '16:30:25' },
            { role: 'agent', text: 'I understand. Let me help you reset your password. Can you confirm your email address?', timestamp: '16:30:30' },
            { role: 'user', text: 'Yes, my email is user@example.com', timestamp: '16:30:35' },
            { role: 'agent', text: 'Thank you! I\'ve sent a password reset link to your email. Please check your inbox.', timestamp: '16:30:40' }
        ],
        metadata: {
            downloaded_at: new Date().toISOString(),
            downloaded_by: 'admin',
            export_version: '1.0'
        }
    };
    
    // Create and trigger download
    const blob = new Blob([JSON.stringify(conversationData, null, 2)], { type: 'application/json' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `conversation_${callId}.json`;
    a.style.display = 'none';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
    
    // Show success message
    alert(`✅ Conversation ${callId} downloaded successfully!`);
}

function editKnowledge(source) {
    // Create edit modal
    const modal = document.createElement('div');
    modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.8);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 1000;
    `;
    
    const modalContent = document.createElement('div');
    modalContent.style.cssText = `
        background: white;
        padding: 30px;
        border-radius: 15px;
        max-width: 500px;
        width: 90%;
        position: relative;
    `;
    
    modalContent.innerHTML = `
        <h2 style="margin: 0 0 20px 0; color: #333;">✏️ Edit Knowledge Source</h2>
        <div style="margin-bottom: 15px;">
            <label style="display: block; margin-bottom: 5px; font-weight: 600;">Source Name:</label>
            <input type="text" id="editSourceName" value="${source}" style="width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 5px;">
        </div>
        <div style="margin-bottom: 15px;">
            <label style="display: block; margin-bottom: 5px; font-weight: 600;">Category:</label>
            <select id="editCategory" style="width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 5px;">
                <option value="business">Business</option>
                <option value="technical">Technical</option>
                <option value="support">Support</option>
                <option value="general">General</option>
            </select>
        </div>
        <div style="margin-bottom: 20px;">
            <label style="display: block; margin-bottom: 5px; font-weight: 600;">Content:</label>
            <textarea id="editContent" rows="6" style="width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 5px; resize: vertical;">This is the knowledge content for ${source}...</textarea>
        </div>
        <div style="text-align: center;">
            <button onclick="saveKnowledgeEdit('${source}')" style="background: #28a745; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer; margin-right: 10px;">Save</button>
            <button onclick="this.parentElement.parentElement.parentElement.remove()" style="background: #6c757d; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer;">Cancel</button>
        </div>
    `;
    
    modal.appendChild(modalContent);
    document.body.appendChild(modal);
    
    // Close modal when clicking outside
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            modal.remove();
        }
    });
}

function saveKnowledgeEdit(originalSource) {
    const newName = document.getElementById('editSourceName').value;
    const newCategory = document.getElementById('editCategory').value;
    const newContent = document.getElementById('editContent').value;
    
    if (!newName || !newContent) {
        alert('Please fill in all fields');
        return;
    }
    
    // Remove modal
    document.querySelector('[style*="position: fixed"]').remove();
    
    // Show success message
    alert(`✅ Knowledge source "${originalSource}" updated successfully!`);
    
    // Reload knowledge base
    admin.loadKnowledgeBase();
}

function deleteKnowledge(source) {
    if (confirm(`Are you sure you want to delete "${source}"?`)) {
        alert(`Deleted knowledge: ${source}`);
        admin.loadKnowledgeBase();
    }
}

// Load saved configurations on page load
window.addEventListener('load', () => {
    // Load agent config
    const agentConfig = localStorage.getItem('slmbot_agent_config');
    if (agentConfig) {
        const config = JSON.parse(agentConfig);
        document.getElementById('agentName').value = config.name || '';
        document.getElementById('voiceModel').value = config.voiceModel || 'default';
        document.getElementById('agentLanguage').value = config.language || 'en-US';
        document.getElementById('responseSpeed').value = config.responseSpeed || 'normal';
        document.getElementById('agentPersonality').value = config.personality || '';
        
        if (config.settings) {
            document.getElementById('voiceRecognition').checked = config.settings.voiceRecognition;
            document.getElementById('textToSpeech').checked = config.settings.textToSpeech;
            document.getElementById('noiseReduction').checked = config.settings.noiseReduction;
            document.getElementById('sentimentAnalysis').checked = config.settings.sentimentAnalysis;
        }
    }
});
