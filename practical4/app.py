from flask import Flask, render_template, jsonify, request
from datetime import datetime, timedelta
import threading
import time

app = Flask(__name__)

# Timer state
timer_state = {
    'running': False,
    'paused': False,
    'remaining_seconds': 0,
    'end_time': None,
    'timer_thread': None
}

timer_lock = threading.Lock()

def timer_worker():
    """Background worker that updates the timer"""
    global timer_state
    
    while True:
        with timer_lock:
            if not timer_state['running'] or timer_state['paused']:
                break
            
            if timer_state['end_time']:
                now = datetime.now()
                remaining = (timer_state['end_time'] - now).total_seconds()
                
                if remaining <= 0:
                    timer_state['remaining_seconds'] = 0
                    timer_state['running'] = False
                    timer_state['paused'] = False
                    break
                else:
                    timer_state['remaining_seconds'] = int(remaining)
        
        time.sleep(0.5)  # Update twice per second

@app.route('/')
def index():
    return render_template('timer.html')

@app.route('/start', methods=['POST'])
def start_timer():
    global timer_state
    
    data = request.get_json()
    hours = int(data.get('hours', 0))
    minutes = int(data.get('minutes', 0))
    seconds = int(data.get('seconds', 0))
    
    total_seconds = hours * 3600 + minutes * 60 + seconds
    
    if total_seconds <= 0:
        return jsonify({'success': False, 'error': 'Invalid time'})
    
    with timer_lock:
        timer_state['remaining_seconds'] = total_seconds
        timer_state['end_time'] = datetime.now() + timedelta(seconds=total_seconds)
        timer_state['running'] = True
        timer_state['paused'] = False
        
        # Start background thread
        if timer_state['timer_thread'] is None or not timer_state['timer_thread'].is_alive():
            timer_state['timer_thread'] = threading.Thread(target=timer_worker, daemon=True)
            timer_state['timer_thread'].start()
    
    return jsonify({'success': True})

@app.route('/pause', methods=['POST'])
def pause_timer():
    global timer_state
    
    with timer_lock:
        if timer_state['running']:
            timer_state['paused'] = not timer_state['paused']
            
            if not timer_state['paused']:
                # Resume: recalculate end time
                timer_state['end_time'] = datetime.now() + timedelta(seconds=timer_state['remaining_seconds'])
                
                # Restart worker thread
                if timer_state['timer_thread'] is None or not timer_state['timer_thread'].is_alive():
                    timer_state['timer_thread'] = threading.Thread(target=timer_worker, daemon=True)
                    timer_state['timer_thread'].start()
    
    return jsonify({'success': True, 'paused': timer_state['paused']})

@app.route('/reset', methods=['POST'])
def reset_timer():
    global timer_state
    
    with timer_lock:
        timer_state['running'] = False
        timer_state['paused'] = False
        timer_state['remaining_seconds'] = 0
        timer_state['end_time'] = None
    
    return jsonify({'success': True})

@app.route('/status', methods=['GET'])
def get_status():
    with timer_lock:
        hours = timer_state['remaining_seconds'] // 3600
        minutes = (timer_state['remaining_seconds'] % 3600) // 60
        seconds = timer_state['remaining_seconds'] % 60
        
        return jsonify({
            'running': timer_state['running'],
            'paused': timer_state['paused'],
            'remaining_seconds': timer_state['remaining_seconds'],
            'hours': hours,
            'minutes': minutes,
            'seconds': seconds
        })

if __name__ == '__main__':
    print("🕐 Countdown Timer running at http://localhost:5002")
    print("Press Ctrl+C to stop the server")
    app.run(debug=True, port=5002, threaded=True)
