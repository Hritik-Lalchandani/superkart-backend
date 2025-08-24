from waitress import serve
from app import app

if __name__ == '__main__':
    # Serve your Flask app on 0.0.0.0:5000
    serve(app, host='0.0.0.0', port=5000)
