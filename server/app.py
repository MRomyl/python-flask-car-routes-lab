existing_models = ['Beedle', 'Crossroads', 'M2', 'Panique']

from flask import Flask

app = Flask(__name__)

# Predefined list of existing car models
existing_models = ["civic", "accord", "camry", "mustang", "corolla"]

# Root route
@app.route('/')
def home():
    return "Welcome to Flatiron Cars"

# Dynamic route for car models
@app.route('/<model>')
def model_route(model):
    if model.lower() in existing_models:
        return f"Flatiron {model} is in our fleet!"
    else:
        return f"No models called {model} exists in our catalog"

if __name__ == "__main__":
    app.run(debug=True)
