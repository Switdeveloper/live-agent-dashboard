# Live Agent Activity Dashboard

A real-time dashboard that simulates live agent activity with updating metrics and logs.

## Features
- Real-time status updates
- Action counters and success rates
- Current task display
- Session uptime tracker
- Activity log with timestamps
- Animated UI effects

## Files
- `index.html` - The main dashboard
- `data_generator.py` - Simulates agent activity by generating data.json
- `data.json` - Generated data file (created automatically)

## How to Run Locally

### Option 1: Separate Terminals (Recommended)
1. Open Terminal 1 and run:
   ```bash
   python data_generator.py
   ```
2. Open Terminal 2 and run:
   ```bash
   python -m http.server 8000
   ```
3. Open your browser and visit: http://localhost:8000

### Option 2: Single Command (Background Processes)
```bash
# Start data generator in background
python data_generator.py &
# Start HTTP server
python -m http.server 8000
```
Then visit http://localhost:8000

### Option 3: Using the Provided Script
```bash
chmod +x start.sh
./start.sh
```
Where start.sh contains:
```bash
#!/bin/bash
python data_generator.py &
python -m http.server 8000
```

## How It Works
- The data generator script runs continuously, updating data.json every 2 seconds with simulated agent activity
- The dashboard (index.html) fetches data.json every 2 seconds via AJAX and updates the display
- No external dependencies required - just Python 3.x and a web browser

## Customization
- Edit data_generator.py to change the types of activities, frequency, or add real data sources
- Modify index.html to change the UI, metrics displayed, or visualization
