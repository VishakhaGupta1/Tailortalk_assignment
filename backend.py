from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, Optional, List
import json
from simple_agent import TitanicSimpleAgent

app = FastAPI(title="Titanic Chat Agent API", version="1.0.0")

# Enable CORS for Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize the Simple Agent (LangChain-style)
agent = TitanicSimpleAgent()

class ChatRequest(BaseModel):
    question: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    answer: str
    visualization: Optional[str] = None
    session_id: str

@app.get("/")
async def root():
    """Root endpoint to check if API is running."""
    return {"message": "Titanic Chat Agent API is running!"}

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "titanic-chat-agent"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Process a chat question about the Titanic dataset using our LangChain-style agent."""
    try:
        # Get answer from the agent
        result = agent.ask_question(request.question)
        
        return ChatResponse(
            answer=result.get("answer", ""),
            visualization=result.get("visualization"),
            session_id=request.session_id or "default"
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing question: {str(e)}")

@app.get("/dataset/info")
async def get_dataset_info():
    """Get information about the Titanic dataset."""
    try:
        from data_loader import get_dataset_info
        return get_dataset_info()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting dataset info: {str(e)}")

@app.get("/examples")
async def get_example_questions():
    """Get example questions that users can ask."""
    examples = [
        "What percentage of passengers were male on the Titanic?",
        "Show me a histogram of passenger ages",
        "What was the average ticket fare?",
        "How many passengers were in each class?",
        "What was the survival rate?",
        "What percentage of passengers were female?",
        "Show me the gender distribution",
        "What was the average age of passengers?"
    ]
    return {"examples": examples}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
