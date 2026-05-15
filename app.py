from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Azure App Service Deployment Successful</h1>"

if __name__ == '__main__':
    app.run()
