# 📊 AI-Powered Sales Data Dashboard

Ask your sales data questions in plain English. This dashboard connects OpenAI's GPT to a Pandas-backed sales dataset, letting you query, filter, and visualize without writing a single line of code.

## 🚀 Features

- **Interactive Dashboard**: Real-time sales data visualization with Plotly charts
- **AI-Powered Queries**: Ask questions in natural language using OpenAI GPT
- **Data Analytics**: Automatic insights including total sales, order metrics, and trends
- **Containerized**: Fully Dockerized for easy deployment
- **Professional UI**: Clean, modern interface with multiple tabs and visualizations

## 🛠️ Tech Stack

- **Python 3.9+**
- **Streamlit**: Web dashboard framework
- **OpenAI API**: Natural language processing
- **Pandas**: Data manipulation
- **Plotly**: Interactive visualizations
- **Docker**: Containerization

## 📋 Prerequisites

- Python 3.9 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- Docker (optional, for containerized deployment)

## 🔧 Local Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd <project-directory>
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### 5. Run the Application

```bash
streamlit run app.py
```

The dashboard will open automatically at `http://localhost:8501`

## 🐳 Docker Deployment

### Build Docker Image

```bash
docker build -t ai-data-dashboard .
```

### Run Docker Container

```bash
docker run -p 8501:8501 -e OPENAI_API_KEY=your_api_key_here ai-data-dashboard
```

Or use environment file:

```bash
docker run -p 8501:8501 --env-file .env ai-data-dashboard
```

Access the dashboard at `http://localhost:8501`

## ☁️ Deploy to Streamlit Cloud

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click "New app"
4. Select your repository and branch
5. Set main file path: `app.py`
6. Add your OpenAI API key in "Advanced settings" → "Secrets":
   ```toml
   OPENAI_API_KEY = "your_api_key_here"
   ```
7. Click "Deploy"

## 📊 Usage Examples

### Natural Language Queries

Try asking questions like:
- "What were the total sales in January?"
- "Show me the top 5 products by sales"
- "What is the average sales by region?"
- "How many unique customers do we have?"
- "What were sales for Laptops in the North region?"

### Dashboard Features

- **Overview Tab**: View key metrics, sales by product/region, and time-series trends
- **AI Query Tab**: Ask natural language questions about your data
- **Raw Data Tab**: Explore the complete dataset and statistics

## 📁 Project Structure

```
.
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── README.md             # Project documentation
├── .env.example          # Environment variables template
├── .gitignore           # Git ignore rules
└── data/
    └── sales_data.csv   # Sample sales dataset
```

## 🔒 Security Notes

- Never commit your `.env` file or expose your API keys
- The `.gitignore` file is configured to exclude sensitive files
- For production, use environment variables or secret management services

## 🔧 Technical Design Decisions

- **Streamlit** chosen over Flask/FastAPI for rapid dashboard iteration; ideal for data-heavy interfaces without frontend boilerplate
- **Docker + docker-compose** for environment reproducibility — the app runs identically locally and in cloud environments
- **OpenAI function calling** (or chat completions with pandas context) to translate natural language → pandas query → result, keeping the LLM grounded in the actual data schema
- **.env.example** pattern ensures API keys are never committed while making setup frictionless for new contributors

## 📸 Screenshots

<!-- Add screenshots of the dashboard here -->
<!-- Recommended: Overview tab, AI Query tab showing a natural language question and its answer -->

## 🤝 Contributing

Feel free to fork this project and customize it for your needs!

## 📝 License

MIT License - feel free to use this project for your portfolio

## 👤 Author

Sakhi Patel - [GitHub](https://github.com/sakhi20)

