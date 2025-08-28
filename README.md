# SmartBot Assistant

A simple, modern conversational AI chatbot built with Flask and Google's Gemini AI model. Features an attractive, responsive web interface for instant AI conversations.

## ✨ Features

- 🧠 **AI-Powered**: Uses Google's Gemini 2.5 Flash model for intelligent conversations
- 💬 **Real-time Chat**: Interactive web interface with typing indicators
- 🎨 **Modern UI**: Beautiful, responsive design with gradient backgrounds
- 📱 **Mobile Friendly**: Optimized for all device sizes
- ⚡ **Lightweight**: Simple stateless design - no database or memory overhead
- 🔄 **Instant Responses**: Each message is processed independently

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google AI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd smartbot-assistant
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   ```

   Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser**
   
   Navigate to `http://localhost:5000`

## 🏗️ Project Structure

```
smartbot-assistant/
├── app.py                 # Main Flask application
├── general.py            # Original chatbot backend (reference)
├── templates/
│   └── index.html        # Chat interface template
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── .env                  # Environment variables (create this)
```

## 🔧 Configuration

### Environment Variables

- `GOOGLE_API_KEY`: Your Google AI API key (required)

### How It Works

The chatbot is designed to be simple and stateless:
- Each message is processed independently
- No conversation history is stored
- No database required
- Perfect for simple AI interactions

## 🎨 UI Features

- **Gradient Backgrounds**: Modern purple-blue gradient theme
- **Glass Morphism**: Semi-transparent chat container with backdrop blur
- **Responsive Design**: Adapts to all screen sizes
- **Smooth Animations**: Fade-in effects and hover animations
- **Typing Indicators**: Shows when AI is processing
- **Auto-resize Input**: Textarea automatically adjusts height
- **Custom Scrollbars**: Styled scrollbars for better UX

## 📱 Usage

1. **Start a Conversation**: Type your message and press Enter or click Send
2. **Get Instant Response**: AI responds immediately to each message
3. **Simple Interface**: Clean, distraction-free chat experience
4. **Responsive**: Works seamlessly on desktop, tablet, and mobile

## 🔒 Security Notes

- Keep your API keys secure and never commit them to version control
- The application is stateless and doesn't store any user data

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production Deployment
```bash
# Using Gunicorn (recommended for production)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Using Waitress (Windows alternative)
pip install waitress
waitress-serve --host=0.0.0.0 --port=5000 app:app
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with [Flask](https://flask.palletsprojects.com/)
- AI powered by [Google Gemini](https://ai.google.dev/)
- UI inspired by modern design principles
- Icons from [Font Awesome](https://fontawesome.com/)

## 📞 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check the troubleshooting section below

## 🔧 Troubleshooting

### Common Issues

1. **API Key Error**: Ensure your `.env` file contains the correct `GOOGLE_API_KEY`
2. **Import Errors**: Make sure all dependencies are installed with `pip install -r requirements.txt`
3. **Port Already in Use**: Change the port in `app.py` or kill the process using the port

### Performance Tips

- Use a production WSGI server like Gunicorn for better performance
- Monitor API usage to stay within Google AI limits
- The stateless design ensures fast response times
