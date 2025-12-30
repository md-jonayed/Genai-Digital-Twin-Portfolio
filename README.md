# Md Jonayed Sarkar - AI Portfolio Website

A modern, interactive portfolio website built with Streamlit featuring AI-powered chat functionality.

## 🚀 Features

- **Interactive Portfolio**: Showcase your projects with searchable tags
- **AI Chat**: Chat with an AI assistant trained on your CV and experience
- **Responsive Design**: Modern UI with custom CSS styling
- **Contact Form**: Integrated contact form for easy communication
- **Downloadable CV**: PDF download functionality

## 📋 Setup Instructions

### 1. Install Dependencies

```bash
# Activate virtual environment
source env/bin/activate

# Install required packages (already done)
pip install streamlit google-generativeai
```

### 2. Configure API Keys

#### Get Gemini API Key:
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

#### Update secrets.toml:
1. Open `.streamlit/secrets.toml`
2. Replace `YOUR_GEMINI_API_KEY_HERE` with your actual API key:
   ```toml
   GEMINI_API_KEY = "your-actual-api-key-here"
   ```

### 3. Add Your CV (Optional)

Place your CV file named `CV.pdf` in the project root directory to enable the download button.

### 4. Setup Contact Form (Optional)

1. Go to [Formspree.io](https://formspree.io/)
2. Create a free account
3. Create a new form
4. Copy your form ID (looks like `xyzabc123`)
5. In `app.py`, replace `YOUR_FORMSPREE_ID` with your actual form ID

## 🎯 Running the Application

```bash
# Activate virtual environment
source env/bin/activate

# Run the app
streamlit run app.py
```

The app will be available at:
- Local: http://localhost:8501
- Network: http://10.100.75.63:8501

## 📁 Project Structure

```
.
├── app.py                          # Main application file
├── CV.pdf                          # Your CV (add this file)
├── .streamlit/
│   ├── secrets.toml               # API keys (DO NOT commit)
│   └── secrets.toml.example       # Example secrets file
├── env/                           # Virtual environment
├── .gitignore                     # Git ignore file
└── README.md                      # This file
```

## 🔒 Security Notes

- **Never commit** `.streamlit/secrets.toml` to version control
- The `.gitignore` file is configured to exclude sensitive files
- Use environment variables or Streamlit secrets for API keys

## 🛠️ Customization

### Update Your Information

Edit `app.py` to customize:
- **Line 38-47**: Update `JONAYED_BIO` with your information
- **Line 51-65**: Update sidebar with your details and links
- **Line 76-81**: Add/modify your projects
- **Line 124-131**: Update your skills and experience
- **Line 136-137**: Update your education

### Styling

Modify the CSS in the `st.markdown()` section (lines 16-35) to change colors, fonts, and layout.

## 📝 License

This project is open source and available for personal use.

## 👤 Contact

**Md Jonayed Sarkar**
- Email: mdjonayed64173@gmail.com
- LinkedIn: [mdjonayedsarkar](https://linkedin.com/in/mdjonayedsarkar)
- GitHub: [md-jonayed](https://github.com/md-jonayed)

---

Built with ❤️ using Streamlit and Google Gemini AI
