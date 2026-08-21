// Global variables
let commandHistory = [];
const maxHistoryItems = 10;

// DOM Elements
const commandInput = document.getElementById('commandInput');
const sendBtn = document.getElementById('sendBtn');
const voiceBtn = document.getElementById('voiceBtn');
const responseContent = document.getElementById('responseContent');
const statusDisplay = document.getElementById('statusDisplay');
const visualizer = document.getElementById('visualizer');
const assistantIcon = document.querySelector('.assistant-icon');
const quickBtns = document.querySelectorAll('.quick-btn');
const historyToggle = document.getElementById('historyToggle');
const commandHistoryDiv = document.getElementById('commandHistory');
const historyList = document.getElementById('historyList');
const clearHistoryBtn = document.getElementById('clearHistory');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadCommandHistory();
    typeWriterEffect('Ready to assist you...', statusDisplay.querySelector('p'));
});

// Type writer effect
function typeWriterEffect(text, element, speed = 50) {
    element.textContent = '';
    let i = 0;
    const interval = setInterval(() => {
        if (i < text.length) {
            element.textContent += text.charAt(i);
            i++;
        } else {
            clearInterval(interval);
        }
    }, speed);
}

// Send command function
async function sendCommand(command) {
    if (!command.trim()) return;
    
    updateStatus('Processing...', 'processing');
    activateVisualizer(true);
    
    try {
        const response = await fetch('/process', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ command: command })
        });
        
        const data = await response.json();
        displayResponse(data.response, data.type || 'text');
        updateStatus('Command executed successfully', 'success');
        addToHistory(command);
        
    } catch (error) {
        console.error('Error:', error);
        displayResponse('Sorry, there was an error processing your request.', 'error');
        updateStatus('Error occurred', 'error');
    } finally {
        activateVisualizer(false);
        commandInput.value = '';
    }
}

// Display response with animation
function displayResponse(text, type) {
    responseContent.style.opacity = '0';
    
    setTimeout(() => {
        if (type === 'weather') {
            responseContent.innerHTML = `
                <div class="weather-response">
                    <i class="fas fa-cloud-sun" style="font-size: 40px; margin-bottom: 15px;"></i>
                    <p>${text}</p>
                </div>
            `;
        } else if (type === 'news') {
            responseContent.innerHTML = `
                <div class="news-response">
                    <i class="fas fa-newspaper" style="font-size: 40px; margin-bottom: 15px;"></i>
                    <p>${text}</p>
                </div>
            `;
        } else {
            responseContent.textContent = text;
        }
        
        responseContent.style.opacity = '1';
        responseContent.style.animation = 'slideUp 0.5s ease';
    }, 300);
}

// Update status
function updateStatus(message, type = 'normal') {
    const statusText = statusDisplay.querySelector('p');
    
    // Color coding based on type
    const colors = {
        processing: '#ffa500',
        success: '#00ff00',
        error: '#ff3b30',
        normal: '#00bcd4'
    };
    
    statusText.style.color = colors[type];
    typeWriterEffect(message, statusText, 30);
}

// Activate visualizer
function activateVisualizer(active) {
    if (active) {
        assistantIcon.classList.add('active');
    } else {
        assistantIcon.classList.remove('active');
    }
}

// Add command to history
function addToHistory(command) {
    const timestamp = new Date().toLocaleTimeString();
    const historyItem = {
        command: command,
        time: timestamp
    };
    
    commandHistory.unshift(historyItem);
    
    // Limit history size
    if (commandHistory.length > maxHistoryItems) {
        commandHistory.pop();
    }
    
    saveCommandHistory();
    updateHistoryDisplay();
}

// Update history display
function updateHistoryDisplay() {
    historyList.innerHTML = '';
    
    commandHistory.forEach((item, index) => {
        const historyItem = document.createElement('div');
        historyItem.className = 'history-item';
        historyItem.innerHTML = `
            <div style="font-weight: 600; margin-bottom: 5px;">${item.command}</div>
            <div style="font-size: 12px; color: #888;">${item.time}</div>
        `;
        historyItem.style.cursor = 'pointer';
        historyItem.addEventListener('click', () => {
            commandInput.value = item.command;
            commandInput.focus();
        });
        historyList.appendChild(historyItem);
    });
}

// Save history to localStorage
function saveCommandHistory() {
    localStorage.setItem('commandHistory', JSON.stringify(commandHistory));
}

// Load history from localStorage
function loadCommandHistory() {
    const saved = localStorage.getItem('commandHistory');
    if (saved) {
        commandHistory = JSON.parse(saved);
        updateHistoryDisplay();
    }
}

// Clear history
clearHistoryBtn.addEventListener('click', () => {
    commandHistory = [];
    saveCommandHistory();
    updateHistoryDisplay();
    updateStatus('History cleared', 'success');
});

// Toggle history
historyToggle.addEventListener('click', () => {
    commandHistoryDiv.classList.toggle('hidden');
});

// Send button click
sendBtn.addEventListener('click', () => {
    sendCommand(commandInput.value);
});

// Enter key press
commandInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendCommand(commandInput.value);
    }
});

// Voice button (Web Speech API)
voiceBtn.addEventListener('click', () => {
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        const recognition = new SpeechRecognition();
        
        recognition.lang = 'en-US';
        recognition.continuous = false;
        recognition.interimResults = false;
        
        recognition.onstart = () => {
            voiceBtn.classList.add('listening');
            updateStatus('Listening...', 'processing');
            activateVisualizer(true);
        };
        
        recognition.onresult = (event) => {
            const transcript = event.results[0][0].transcript;
            commandInput.value = transcript;
            sendCommand(transcript);
        };
        
        recognition.onerror = (event) => {
            console.error('Speech recognition error:', event.error);
            updateStatus('Voice recognition failed', 'error');
        };
        
        recognition.onend = () => {
            voiceBtn.classList.remove('listening');
            activateVisualizer(false);
        };
        
        recognition.start();
    } else {
        alert('Speech recognition is not supported in your browser. Please use Chrome or Edge.');
    }
});

// Quick command buttons
quickBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        const command = btn.getAttribute('data-command');
        commandInput.value = command;
        sendCommand(command);
    });
});

// Smooth scroll for response container
responseContent.addEventListener('DOMSubtreeModified', () => {
    responseContent.scrollTop = responseContent.scrollHeight;
});

// Easter egg - Double click on logo
document.querySelector('.logo-container').addEventListener('dblclick', () => {
    const colors = ['#00bcd4', '#8a2be2', '#ff1744', '#00ff00', '#ffa500'];
    const randomColor = colors[Math.floor(Math.random() * colors.length)];
    document.querySelector('.logo-container i').style.background = `linear-gradient(135deg, ${randomColor}, ${colors[(colors.indexOf(randomColor) + 1) % colors.length]})`;
});

// Add ripple effect to buttons
function createRipple(event) {
    const button = event.currentTarget;
    const ripple = document.createElement('span');
    const diameter = Math.max(button.clientWidth, button.clientHeight);
    const radius = diameter / 2;
    
    ripple.style.width = ripple.style.height = `${diameter}px`;
    ripple.style.left = `${event.clientX - button.offsetLeft - radius}px`;
    ripple.style.top = `${event.clientY - button.offsetTop - radius}px`;
    ripple.classList.add('ripple');
    
    const existingRipple = button.getElementsByClassName('ripple')[0];
    if (existingRipple) {
        existingRipple.remove();
    }
    
    button.appendChild(ripple);
}

// Add ripple CSS dynamically
const style = document.createElement('style');
style.textContent = `
    .ripple {
        position: absolute;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.6);
        transform: scale(0);
        animation: ripple-animation 0.6s ease-out;
        pointer-events: none;
    }
    
    @keyframes ripple-animation {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Apply ripple to all buttons
document.querySelectorAll('button').forEach(button => {
    button.addEventListener('click', createRipple);
});
