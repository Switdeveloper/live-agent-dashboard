import json
import time
import random
from datetime import datetime

# Possible actions
actions = [
    {"message": "Analyzing user request", "type": "info"},
    {"message": "Searching files for relevant code", "type": "info"},
    {"message": "Reading file: /root/.hermes/skills/github/github-auth/SKILL.md", "type": "info"},
    {"message": "Executing terminal command: gh repo list", "type": "info"},
    {"message": "Creating pull request #42", "type": "success"},
    {"message": "Reviewing code changes in email-scout/index.html", "type": "info"},
    {"message": "Running tests: pytest tests/", "type": "info"},
    {"message": "Test suite passed: 15 passed, 2 failed", "type": "warning"},
    {"message": "Fixing bug in progress tracking", "type": "info"},
    {"message": "Updating dependencies", "type": "info"},
    {"message": "Deploying to GitHub Pages", "type": "success"},
    {"message": "Error: Failed to connect to API", "type": "error"},
    {"message": "Generating dashboard HTML", "type": "info"},
    {"message": "Processing user feedback", "type": "info"},
    {"message": "Optimizing database query", "type": "info"},
]

# Possible statuses
statuses = [
    "Initializing...",
    "Listening for commands",
    "Processing request",
    "Searching knowledge base",
    "Executing task",
    "Reviewing code",
    "Running tests",
    "Waiting for input",
    "Idle",
    "Updating dashboard"
]

# Possible current tasks
tasks = [
    "Code review",
    "Feature development",
    "Bug fixing",
    "Research",
    "Documentation",
    "Testing",
    "Deployment",
    "Optimization",
    "Refactoring",
    "Idle"
]

def generate_data():
    # Simulate some randomness
    total_actions = random.randint(50, 200)
    successful_actions = int(total_actions * random.uniform(0.7, 0.95))
    
    # Generate a few recent actions
    num_recent = random.randint(1, 3)
    recent_actions = []
    for _ in range(num_recent):
        action = random.choice(actions)
        recent_actions.append(action)
    
    data = {
        "status": random.choice(statuses),
        "total_actions": total_actions,
        "successful_actions": successful_actions,
        "current_task": random.choice(tasks),
        "latest_action": random.choice(recent_actions) if recent_actions else None,
        "timestamp": datetime.now().isoformat()
    }
    
    return data

if __name__ == "__main__":
    while True:
        data = generate_data()
        with open('data.json', 'w') as f:
            json.dump(data, f, indent=2)
        time.sleep(2)  # Update every 2 seconds
