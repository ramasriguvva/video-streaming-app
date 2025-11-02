from flask import Flask, render_template, send_file
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video')
def video():
    video_path = os.path.join('static', 'videos', 'sample.mp4')
    return send_file(video_path, mimetype='video/mp4')

if __name__ == '__main__':
    # Listen on all interfaces (for container use)
    app.run(host='0.0.0.0', port=5000)
