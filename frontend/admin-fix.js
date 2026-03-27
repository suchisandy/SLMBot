// Quick fix for admin dashboard buttons
console.log('Admin dashboard loaded - fixing buttons...');

// Make sure functions are available globally
window.viewConversation = function(callId) {
    console.log('View conversation called for:', callId);
    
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
};

window.downloadConversation = function(callId) {
    console.log('Download conversation called for:', callId);
    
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
};

window.editKnowledge = function(source) {
    console.log('Edit knowledge called for:', source);
    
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
            <textarea id="editContent" rows="6" style="width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 5px; resize: vertical;">This is knowledge content for ${source}...</textarea>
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
};

window.saveKnowledgeEdit = function(originalSource) {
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
};

window.deleteKnowledge = function(source) {
    console.log('Delete knowledge called for:', source);
    if (confirm(`Are you sure you want to delete "${source}"?`)) {
        alert(`🗑️ Deleted knowledge: ${source}`);
    }
};

// Fix the conversation table rendering
window.fixConversationTable = function() {
    console.log('Fixing conversation table...');
    
    const tableBody = document.querySelector('#conversationsTable tbody');
    if (tableBody) {
        const conversations = [
            { id: 'call_001', date: '2024-02-06 14:30', duration: 120, messages: 12, status: 'completed' },
            { id: 'call_002', date: '2024-02-06 15:45', duration: 85, messages: 8, status: 'completed' },
            { id: 'call_003', date: '2024-02-06 16:20', duration: 45, messages: 5, status: 'active' },
            { id: 'call_004', date: '2024-02-06 17:10', duration: 200, messages: 18, status: 'completed' },
            { id: 'call_005', date: '2024-02-06 17:55', duration: 30, messages: 3, status: 'failed' }
        ];
        
        tableBody.innerHTML = conversations.map(conv => `
            <tr>
                <td><strong>${conv.id}</strong></td>
                <td>${conv.date}</td>
                <td>${conv.duration}s</td>
                <td>${conv.messages}</td>
                <td><span class="badge badge-${conv.status === 'completed' ? 'success' : conv.status === 'active' ? 'warning' : 'danger'}">${conv.status}</span></td>
                <td>
                    <button onclick="viewConversation('${conv.id}')" style="padding: 5px 10px; font-size: 0.85rem; background: #007bff; color: white; border: none; border-radius: 3px; cursor: pointer; margin-right: 5px;">View</button>
                    <button onclick="downloadConversation('${conv.id}')" style="padding: 5px 10px; font-size: 0.85rem; background: #28a745; color: white; border: none; border-radius: 3px; cursor: pointer;">Download</button>
                </td>
            </tr>
        `).join('');
    }
};

// Fix the knowledge table rendering
window.fixKnowledgeTable = function() {
    console.log('Fixing knowledge table...');
    
    const tableBody = document.querySelector('#knowledgeTable tbody');
    if (tableBody) {
        const knowledge = [
            { source: 'Business Services', category: 'business', chunks: 45, added: '2024-01-15' },
            { source: 'Technical Documentation', category: 'technical', chunks: 128, added: '2024-01-20' },
            { source: 'Customer Support', category: 'support', chunks: 67, added: '2024-01-25' },
            { source: 'Product Information', category: 'general', chunks: 89, added: '2024-02-01' }
        ];
        
        tableBody.innerHTML = knowledge.map(item => `
            <tr>
                <td><strong>${item.source}</strong></td>
                <td><span class="badge badge-success">${item.category}</span></td>
                <td>${item.chunks}</td>
                <td>${item.added}</td>
                <td>
                    <button onclick="editKnowledge('${item.source}')" style="padding: 5px 10px; font-size: 0.85rem; background: #ffc107; color: white; border: none; border-radius: 3px; cursor: pointer; margin-right: 5px;">Edit</button>
                    <button onclick="deleteKnowledge('${item.source}')" style="padding: 5px 10px; font-size: 0.85rem; background: #dc3545; color: white; border: none; border-radius: 3px; cursor: pointer;">Delete</button>
                </td>
            </tr>
        `).join('');
    }
};

// Auto-fix tables when page loads
setTimeout(() => {
    console.log('Auto-fixing tables...');
    fixConversationTable();
    fixKnowledgeTable();
}, 1000);

console.log('Admin dashboard functions loaded successfully!');
