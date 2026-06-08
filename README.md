# AI BI Analyst - Local AI-Powered Business Intelligence

A free, fully local, lightweight business intelligence analysis tool powered by open-source AI. Ask business questions in natural language and get instant SQL queries, analysis, charts, and PDF reports.

## Features

✅ **Natural Language Processing** - Ask questions in plain English
✅ **AI-Powered SQL Generation** - Automatic safe SQL query generation
✅ **Data Analysis** - Statistical analysis with pandas/scipy
✅ **Interactive Charts** - Plotly visualizations
✅ **Business Insights** - Automated insight generation
✅ **PDF Reports** - Export professional reports
✅ **100% Local** - No cloud, no subscriptions
✅ **Free & Open Source** - Built with open-source tools
✅ **Production Ready** - SQLAlchemy ORM, proper error handling, logging

## Requirements

- Python 3.11+
- Ollama (local LLM runtime) - https://ollama.ai
- 4GB+ RAM
- SQLite or PostgreSQL (optional)

## Quick Start

### 1. Prerequisites Setup

#### Install Ollama
- Download from https://ollama.ai
- Run: `ollama serve`
- In another terminal, pull the model: `ollama pull llama3.2:1b`

Verify Ollama is running:
```bash
curl http://localhost:11434/api/tags
```

### 2. Clone and Navigate

```bash
cd ai-bi-analyst
```

### 3. Create Python Virtual Environment (Windows)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**For Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Create Sample Database

```bash
python -c "from app.utils.sample_data import create_sample_database; create_sample_database()"
```

This creates `data/business_data.db` with sample sales, products, and customer data.

### 6. Start the Backend (FastAPI)

**Windows:**
```powershell
uvicorn app.api.main:app --reload --host 0.0.0.0 --port 8000
```

**Linux/macOS:**
```bash
uvicorn app.api.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: http://localhost:8000

API docs: http://localhost:8000/docs

### 7. Start the Frontend (Streamlit)

**In another terminal (with venv activated):**

**Windows:**
```powershell
streamlit run app/ui/streamlit_app.py --server.port 8501
```

**Linux/macOS:**
```bash
streamlit run app/ui/streamlit_app.py --server.port 8501
```

The UI will be available at: http://localhost:8501

### 8. Start Asking Questions!

Try these sample questions with the demo database:

- "What are the top 5 products by total sales?"
- "Show me sales by region for the last quarter"
- "What is the average order value by salesperson?"
- "List all products in the Electronics category with their stock levels"
- "Show me sales trends over time"

## Project Structure

```
ai-bi-analyst/
├── app/
│   ├── api/
│   │   └── main.py                  # FastAPI REST endpoints
│   ├── ui/
│   │   └── streamlit_app.py         # Streamlit web interface
│   ├── core/
│   │   ├── config.py                # Configuration management
│   │   └── db.py                    # Database setup & session
│   ├── services/
│   │   ├── llm_service.py           # Ollama integration
│   │   ├── sql_service.py           # SQL generation & validation
│   │   ├── analytics_service.py     # Statistical analysis
│   │   ├── charts_service.py        # Chart generation
│   │   └── report_service.py        # PDF report generation
│   ├── prompts/
│   │   ├── sql_prompt.txt           # SQL generation prompt
│   │   └── system_prompt.txt        # System prompt template
│   └── utils/
│       └── sample_data.py           # Demo data setup
├── data/
│   └── business_data.db             # SQLite database (created on setup)
├── reports/
│   └── *.pdf                        # Generated PDF reports
├── requirements.txt                 # Python dependencies
├── .env                             # Configuration (local)
├── .env.example                     # Configuration template
└── README.md                        # This file
```

## API Endpoints

### Health Check
```
GET /health
```
Returns API and Ollama status.

### Analyze Question
```
POST /analyze
{
  "question": "What are the top products by sales?",
  "generate_report": true
}
```
Main endpoint - analyzes question and returns results.

### Generate SQL
```
POST /generate-sql
{
  "question": "What are sales by region?"
}
```
Returns generated SQL query.

### Validate SQL
```
POST /validate-sql
{
  "sql_query": "SELECT * FROM sales"
}
```
Validates SQL for safety.

### Get Schema
```
GET /schema
```
Returns database schema information.

### List Reports
```
GET /reports
```
Lists generated PDF reports.

### Download Report
```
GET /reports/{report_name}
```
Downloads a specific PDF report.

## Configuration (.env)

```env
# Ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:1b

# Database
DATABASE_URL=sqlite:///./data/business_data.db
DATABASE_ECHO=False

# API
API_HOST=0.0.0.0
API_PORT=8000

# Streamlit
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=localhost

# Application
LOG_LEVEL=INFO
DEBUG=False
MAX_QUERY_TIMEOUT=30
```

Change these values in `.env` to customize behavior.

## SQL Safety Features

The application enforces strict SQL safety:

✅ **SELECT-Only** - Only SELECT queries are allowed
✅ **No Dangerous Keywords** - Blocks DROP, DELETE, UPDATE, INSERT, etc.
✅ **No Multiple Statements** - Prevents stacked queries
✅ **Schema Validation** - Validates table and column names
✅ **Syntax Checking** - Basic SQL syntax validation

## Using with PostgreSQL

To use PostgreSQL instead of SQLite:

1. Install PostgreSQL
2. Create a database:
   ```sql
   CREATE DATABASE bi_analyst;
   ```
3. Update `.env`:
   ```env
   DATABASE_URL=postgresql://user:password@localhost/bi_analyst
   ```
4. Restart the API

The app uses SQLAlchemy, so it works with any supported database.

## Troubleshooting

### "Ollama not accessible"
- Check that Ollama is running: `ollama serve`
- Check URL in .env matches Ollama listen address
- On Windows, Ollama typically runs at `http://localhost:11434`

### "API connection refused"
- Ensure FastAPI is running: `uvicorn app.api.main:app --reload`
- Check port 8000 is not in use
- On Windows, you may need to allow firewall access

### "Database not found"
- Run: `python -c "from app.utils.sample_data import create_sample_database; create_sample_database()"`
- Check `data/` folder exists

### "SQL generation fails"
- Ensure Ollama model is pulled: `ollama pull llama3.2:1b`
- Check question is specific enough
- Try simpler questions first

### "Charts not displaying"
- Try refreshing the Streamlit page
- Check browser console for JavaScript errors
- Ensure Plotly is installed: `pip install plotly`

## Performance Tips

1. **Use smaller Ollama models** for faster responses
   ```bash
   ollama pull mistral:7b    # Faster than llama2
   ollama pull neural-chat   # Good balance
   ```

2. **Increase timeout for large datasets**
   ```env
   MAX_QUERY_TIMEOUT=60
   ```

3. **Use PostgreSQL for large databases**
   - SQLite is fine for <1GB databases
   - PostgreSQL scales better

4. **Cache results** in Streamlit
   - Already implemented with `@st.cache_data`

## Development

### Adding Custom Prompts

Edit `app/prompts/sql_prompt.txt` to customize SQL generation.

### Adding Custom Analysis

Extend `AnalyticsService` in `app/services/analytics_service.py`.

### Adding Custom Charts

Extend `ChartService` in `app/services/charts_service.py`.

### Logging

Application logs are shown in terminal. Set `LOG_LEVEL=DEBUG` in `.env` for detailed logs.

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│          Streamlit UI (Browser)                         │
│     - Question input                                    │
│     - Results display                                   │
│     - Chart visualization                               │
└────────────────┬────────────────────────────────────────┘
                 │ HTTP
┌────────────────▼────────────────────────────────────────┐
│          FastAPI Backend                                │
│     - /analyze (main endpoint)                          │
│     - /generate-sql                                     │
│     - /schema                                           │
└────────────────┬────────────────────────────────────────┘
        ┌────────┴────────┬────────────────────────┐
        │                 │                        │
┌───────▼──────┐  ┌──────▼────────┐  ┌───────────▼──┐
│ Ollama LLM   │  │ SQLAlchemy    │  │ Pandas/Plotly│
│ (llama3.2:1b)│  │ (SQLite/PG)   │  │ (Analytics)  │
└──────────────┘  └───────────────┘  └──────────────┘
```

## Performance Benchmarks

Typical response times (with llama3.2:1b on 4GB RAM):
- SQL generation: 2-5 seconds
- Query execution: <1 second
- Analysis: <1 second
- Chart generation: <1 second
- **Total end-to-end: 3-7 seconds**

## Limitations

- **Model Quality**: llama3.2:1b is small; accuracy improves with larger models
- **Complex Queries**: Multi-table joins may require clearer questions
- **Data Size**: Best with <1M rows (SQLite limit)
- **Response Time**: Dependent on Ollama model size and system resources

## Future Enhancements

- [ ] Multi-database support (auto-connect to any DB)
- [ ] Advanced caching layer
- [ ] Query result caching
- [ ] Custom model support
- [ ] Real-time data streaming
- [ ] Scheduled reports
- [ ] Team collaboration features
- [ ] Web-based report sharing

## License

Open source - use freely for personal and commercial use.

## Credits

Built with:
- **FastAPI** - Modern Python web framework
- **Streamlit** - Rapid UI development
- **Ollama** - Local LLM runtime
- **SQLAlchemy** - ORM toolkit
- **Pandas** - Data analysis
- **Plotly** - Interactive charts
- **ReportLab** - PDF generation

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review logs in the terminal
3. Verify Ollama is running
4. Ensure database exists

## Getting Started Example

```bash
# Terminal 1: Start Ollama
ollama serve

# Terminal 2: Activate venv and start API
.\venv\Scripts\Activate.ps1
uvicorn app.api.main:app --reload

# Terminal 3: Activate venv and start UI
.\venv\Scripts\Activate.ps1
streamlit run app/ui/streamlit_app.py

# Browser: Navigate to http://localhost:8501
# Ask: "What are the top 5 products by sales?"
```

---

**Happy analyzing!** 📊✨

For the latest updates and contributions, visit the project repository.
