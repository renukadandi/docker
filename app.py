from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1> Hello from docker!</h1><p>This is running inside a container.</p>"

@app.route("/health")
def health():
        return{"status": "healthy"}, 200

    
@app.route('/hospital_dashboard')
def hospital_dashboard():
    return """
    <html>
        <head>
            <title>Hospital Dashboard</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }
                .dashboard { background-color: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
                h1 { color: #333; }
                .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; margin-top: 20px; }
                .stat-card { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 8px; text-align: center; }
                .stat-value { font-size: 32px; font-weight: bold; }
                .stat-label { font-size: 14px; margin-top: 5px; }
            </style>
        </head>
        <body>
            <div class="dashboard">
                <h1>🏥 Hospital Dashboard</h1>
                <div class="stats">
                    <div class="stat-card">
                        <div class="stat-value">145</div>
                        <div class="stat-label">Total Patients</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">12</div>
                        <div class="stat-label">Available Beds</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">98%</div>
                        <div class="stat-label">System Health</div>
                    </div>
                </div>
            </div>
        </body>
    </html>
    """



if __name__ == "__main__":
    #use debug only in development
    app.run(host="0.0.0.0", port=5000, debug=False)


