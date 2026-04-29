# ReplyBot

ReplyBot is an AI-powered chatbot SaaS designed specifically for Indian small businesses to automate responses on WhatsApp and Instagram.

## Features

- **Auto-reply on WhatsApp and Instagram**: Automatically respond to customer inquiries on popular messaging platforms.
- **Free AI Model**: Utilizes OpenRouter's free tier with Nvidia models for cost-effective AI responses.
- **Simple Dashboard**: Easy-to-use interface to monitor and configure your bot.
- **Free Hosting**: Designed to run on free hosting platforms like Render.com.

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML, CSS, JavaScript
- **Hosting**: Render.com (or any other free hosting that supports Docker or Python)

## Project Structure

```
replybot/
├── backend/
│   ├── main.py          # FastAPI application
│   └── requirements.txt # Python dependencies
├── frontend/
│   ├── index.html       # Main dashboard page
│   ├── style.css        # Stylesheet
│   └── script.js        # Frontend JavaScript
└── README.md            # This file
```

## Setup Instructions

1. **Clone the repository** (or copy the files to your local machine):
   ```
   git clone <your-repository-url>
   cd replybot
   ```

2. **Set up the backend**:
   ```
   cd backend
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Environment Variables**:
   Create a `.env` file in the `backend` directory with the following variables:
   ```
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   # For WhatsApp and Instagram, you would need to set up their respective APIs
   # and add the necessary credentials here (e.g., access tokens, verify tokens, etc.)
   ```

4. **Run the application**:
   ```
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```
   The dashboard will be available at `http://localhost:8000`.

5. **Deploy to Render.com**:
   - Push your code to a GitHub repository.
   - In Render.com, create a new Web Service.
   - Connect your repository and set the build command to `pip install -r requirements.txt`.
   - Set the start command to `uvicorn main:app --host 0.0.0.0 --port $PORT`.
   - Add the environment variables (OPENROUTER_API_KEY, etc.) in the Render dashboard.

## Note on WhatsApp and Instagram Integration

This project currently includes placeholder webhook endpoints for WhatsApp and Instagram. To enable full functionality:

1. **WhatsApp**:
   - Set up a WhatsApp Business Account.
   - Use the WhatsApp Business API or a sandbox for testing.
   - Replace the placeholder webhook with actual message processing logic.

2. **Instagram**:
   - For basic automation, you can use the Instagram Basic Display API or Instagram Graph API.
   - Set up a Facebook Developer account and create an Instagram app.
   - Replace the placeholder webhook with actual message processing logic.

## Future Enhancements

- Database integration (e.g., SQLite, PostgreSQL) for persistent storage.
- User authentication and multi-business support.
- Advanced AI model fine-tuning for business-specific responses.
- Analytics dashboard to track message volume and response times.
- Multi-language support (especially Hindi and other regional Indian languages).

## License

This project is open source and available under the MIT License.

## Contact

For questions or support, please open an issue in the repository.

```
