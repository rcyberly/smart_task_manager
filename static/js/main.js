const socket = io();

// Listen for real-time notifications from the server
socket.on('notify_update', (data) => {
    console.log("Real-time Update received:", data.message);
    fetchTasks(); // Refresh the list automatically
});

// Function to fetch tasks and analytics from our REST API
async function fetchTasks() {
    try {
        const response = await fetch('/api/tasks');
        const data = await response.json();
        
        // Update Analytics Section
        document.getElementById('total-tasks').innerText = data.stats.total;
        document.getElementById('completed-tasks').innerText = data.stats.completed;
        document.getElementById('pending-tasks').innerText = data.stats.pending;
        document.getElementById('completion-rate').innerText = data.stats.completion_rate + "%";

        // Update Task List UI
        const taskList = document.getElementById('task-list');
        taskList.innerHTML = '';

        data.tasks.forEach(task => {
            const item = document.createElement('li');
            item.className = `list-group-item d-flex justify-content-between align-items-center`;
            
            // Check if task is completed to style it
            const titleStyle = task.status === 'Completed' ? 'text-decoration: line-through; color: gray;' : '';
            const buttonHtml = task.status === 'Completed' 
                ? '<span class="text-success">Done ✓</span>' 
                : `<button class="btn btn-sm btn-success" onclick="completeTask(${task.id})">Complete</button>`;

            item.innerHTML = `
                <div>
                    <span style="${titleStyle}">${task.title}</span> 
                    <span class="badge bg-info text-dark ms-2">${task.priority}</span>
                </div>
                ${buttonHtml}
            `;
            taskList.appendChild(item);
        });
    } catch (error) {
        console.error("Error fetching tasks:", error);
    }
}

// NEW: Function to complete a task via API
async function completeTask(taskId) {
    const response = await fetch(`/api/tasks/${taskId}`, {
        method: 'PUT',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ status: 'Completed' })
    });

    if (response.ok) {
        // Notify other clients via Socket.IO
        socket.emit('task_change', { message: "A task was completed!" });
        fetchTasks(); // Refresh the current UI
    }
}

// Function to add a task via API
async function addTask() {
    const titleInput = document.getElementById('task-title');
    const priority = document.getElementById('task-priority').value;

    if (!titleInput.value) return alert("Please enter a task name");

    const response = await fetch('/api/tasks', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ title: titleInput.value, priority: priority })
    });

    if (response.ok) {
        titleInput.value = ''; // Clear input
        socket.emit('task_change', { message: "A new task was added!" });
        fetchTasks(); 
    }
}

// Initial load
document.addEventListener('DOMContentLoaded', fetchTasks);