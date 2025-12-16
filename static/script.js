// Global state
let currentConfig = {};

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadConfig();
    setupEventListeners();
});

// Setup event listeners
function setupEventListeners() {
    const form = document.getElementById('settingsForm');
    const resetBtn = document.getElementById('resetBtn');

    form.addEventListener('submit', handleSubmit);
    resetBtn.addEventListener('click', handleReset);
}

// Load current configuration
async function loadConfig() {
    try {
        const response = await fetch('/api/config');
        if (!response.ok) throw new Error('Failed to load configuration');

        currentConfig = await response.json();
        populateForm(currentConfig);
    } catch (error) {
        showNotification('Error loading configuration: ' + error.message, 'error');
    }
}

// Populate form with config data
function populateForm(config) {
    // User Information
    document.getElementById('user_name').value = config.user_name || '';
    document.getElementById('user_role').value = config.user_role || '';
    document.getElementById('user_context').value = config.user_context || '';

    // Time Availability
    document.getElementById('timezone').value = config.timezone || 'UTC';
    document.getElementById('work_hours_start').value = config.work_hours_start || '09:00';
    document.getElementById('work_hours_end').value = config.work_hours_end || '17:00';

    // Work days checkboxes
    const workDays = config.work_days || ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'];
    document.querySelectorAll('input[name="work_days"]').forEach(checkbox => {
        checkbox.checked = workDays.includes(checkbox.value);
    });

    // Script Execution Settings
    document.getElementById('default_timeout').value = config.default_timeout || 30;
    document.getElementById('max_concurrent_executions').value = config.max_concurrent_executions || 5;
    document.getElementById('enable_auto_retry').checked = config.enable_auto_retry || false;
    document.getElementById('max_retries').value = config.max_retries || 3;

    // Notification Settings
    document.getElementById('notification_email').value = config.notification_email || '';
    document.getElementById('webhook_url').value = config.webhook_url || '';
    document.getElementById('notify_on_success').checked = config.notify_on_success || false;
    document.getElementById('notify_on_failure').checked = config.notify_on_failure !== undefined ? config.notify_on_failure : true;

    // Environment Variables
    const envVars = config.custom_env_vars || {};
    document.getElementById('custom_env_vars').value = JSON.stringify(envVars, null, 2);

    // Logging Settings
    document.getElementById('enable_detailed_logging').checked = config.enable_detailed_logging !== undefined ? config.enable_detailed_logging : true;
    document.getElementById('log_retention_days').value = config.log_retention_days || 30;
}

// Get form data
function getFormData() {
    const formData = {};

    // User Information
    formData.user_name = document.getElementById('user_name').value;
    formData.user_role = document.getElementById('user_role').value;
    formData.user_context = document.getElementById('user_context').value;

    // Time Availability
    formData.timezone = document.getElementById('timezone').value;
    formData.work_hours_start = document.getElementById('work_hours_start').value;
    formData.work_hours_end = document.getElementById('work_hours_end').value;

    // Work days
    formData.work_days = Array.from(document.querySelectorAll('input[name="work_days"]:checked'))
        .map(checkbox => checkbox.value);

    // Script Execution Settings
    formData.default_timeout = parseInt(document.getElementById('default_timeout').value);
    formData.max_concurrent_executions = parseInt(document.getElementById('max_concurrent_executions').value);
    formData.enable_auto_retry = document.getElementById('enable_auto_retry').checked;
    formData.max_retries = parseInt(document.getElementById('max_retries').value);

    // Notification Settings
    formData.notification_email = document.getElementById('notification_email').value;
    formData.webhook_url = document.getElementById('webhook_url').value;
    formData.notify_on_success = document.getElementById('notify_on_success').checked;
    formData.notify_on_failure = document.getElementById('notify_on_failure').checked;

    // Environment Variables - parse JSON
    try {
        const envVarsText = document.getElementById('custom_env_vars').value.trim();
        formData.custom_env_vars = envVarsText ? JSON.parse(envVarsText) : {};
    } catch (error) {
        throw new Error('Invalid JSON in Environment Variables field');
    }

    // Logging Settings
    formData.enable_detailed_logging = document.getElementById('enable_detailed_logging').checked;
    formData.log_retention_days = parseInt(document.getElementById('log_retention_days').value);

    return formData;
}

// Handle form submission
async function handleSubmit(e) {
    e.preventDefault();

    try {
        const formData = getFormData();

        const response = await fetch('/api/config', {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to save configuration');
        }

        const updatedConfig = await response.json();
        currentConfig = updatedConfig;

        showNotification('Settings saved successfully!', 'success');
    } catch (error) {
        showNotification('Error saving settings: ' + error.message, 'error');
    }
}

// Handle reset
async function handleReset() {
    if (!confirm('Are you sure you want to reset all settings to defaults?')) {
        return;
    }

    try {
        const response = await fetch('/api/config/reset', {
            method: 'POST'
        });

        if (!response.ok) {
            throw new Error('Failed to reset configuration');
        }

        const resetConfig = await response.json();
        currentConfig = resetConfig;
        populateForm(resetConfig);

        showNotification('Settings reset to defaults', 'success');
    } catch (error) {
        showNotification('Error resetting settings: ' + error.message, 'error');
    }
}

// Show notification
function showNotification(message, type = 'success') {
    const notification = document.getElementById('notification');
    notification.textContent = message;
    notification.className = `notification ${type}`;

    // Auto-hide after 5 seconds
    setTimeout(() => {
        notification.classList.add('hidden');
    }, 5000);
}
