# Buddy - Your Personal Chatbot

A simple yet powerful chatbot built with Flask and Streamlit.

## Features

- Interactive chat interface
- Responsive design
- Easy to deploy
- Customizable responses

## Setup and Installation

1. Clone the repository
   ```bash
   git clone <your-repo-url>
   cd windsurf-project
   ```

2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Running Locally

### Option 1: Run Flask App Only
```bash
python app.py
```
Then open your browser to `http://localhost:5000`

### Option 2: Run Streamlit Interface
```bash
streamlit run streamlit_app.py
```
Then open your browser to `http://localhost:8501`

## Deployment

### Deploying to Streamlit Cloud

1. Push your code to a GitHub repository
2. Go to [Streamlit Cloud](https://share.streamlit.io/)
3. Click "New app" and select your repository
4. Set the main file path to `streamlit_app.py`
5. Click "Deploy!"

### Deploying Flask API

For production, you can deploy the Flask app to services like:
- Heroku
- PythonAnywhere
- Google Cloud Run
- AWS Elastic Beanstalk

## Customization

Edit the `get_buddy_response` function in `app.py` to customize the bot's responses.

## License

MIT
