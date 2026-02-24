# Titanic Dataset Chat Agent

A friendly chatbot that analyzes the Titanic dataset using natural language queries.

## Features 🚀

- **Natural Language Questions**: Ask questions in plain English
- **Text Responses**: Get clear, formatted answers
- **Interactive Visualizations**: View data insights with charts
- **Real-time Analysis**: Live data processing and responses

## Technical Stack 🛠️

- **Backend**: Python with FastAPI
- **Agent Framework**: LangChain (LangChain-style implementation)
- **Frontend**: Streamlit

## Setup Instructions 📋

1. **Install Dependencies:**
```bash
pip install -r requirements.txt
```

2. **Run the Backend:**
```bash
python backend.py
```

3. **Run the Frontend:**
```bash
streamlit run frontend.py
```

4. **Access the Application:**
- Frontend: http://localhost:8501
- Backend API: http://localhost:8000

## Example Questions 💬

Try asking these questions:

- "What percentage of passengers were male on the Titanic?"
- "Show me a histogram of passenger ages"
- "What was the average ticket fare?"
- "How many passengers were in each class?"
- "What was the survival rate?"
- "Show me the gender distribution"

## Project Structure 📁

```
titanic-chat-agent/
├── backend.py              # FastAPI server with LangChain agent
├── frontend.py             # Streamlit chat interface
├── simple_agent.py         # LangChain-style data analysis agent
├── data_loader.py          # Titanic dataset loading and preparation
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## How It Works 🔧

1. **Data Loading**: Automatically downloads and caches the Titanic dataset
2. **Question Processing**: LangChain-style agent routes questions to appropriate tools
3. **Data Analysis**: Specialized tools calculate statistics and create visualizations
4. **Response Generation**: Returns text answers and interactive charts
5. **User Interface**: Clean Streamlit chat interface displays results

## Dataset Information 📊

The application uses the Titanic dataset with 887 passengers and includes:
- Passenger survival status
- Ticket class (1st, 2nd, 3rd)
- Gender distribution
- Age statistics
- Fare information
- Family relationships

## Technologies Used

- FastAPI for robust backend API
- LangChain for agent-style tool architecture
- Streamlit for beautiful frontend
- Plotly for interactive visualizations
- Pandas for data analysis
