# Multi-Model Chatbot Playground

A Streamlit application for comparing AI models side-by-side using the Groq API. This tool allows users to interact with multiple AI models simultaneously and compare their responses in real-time.

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    Streamlit Frontend                           │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
│  │  Sidebar    │  │   Model A   │  │       Model B           │  │
│  │ Parameters  │  │   Column    │  │       Column            │  │
│  │             │  │             │  │                         │  │
│  │ • Temp      │  │ ┌─────────┐ │  │ ┌─────────────────────┐ │  │
│  │ • Max Tokens│  │ │Messages │ │  │ │     Messages        │ │  │
│  │ • Stream    │  │ │Display  │ │  │ │     Display         │ │  │
│  │ • JSON Mode │  │ └─────────┘ │  │ └─────────────────────┘ │  │
│  │ • Top P     │  └─────────────┘  └─────────────────────────┘  │
│  │ • Stop Seq  │                                               │
│  └─────────────┘           ┌─────────────────┐                 │
│                            │  Chat Input     │                 │
│                            └─────────────────┘                 │
└─────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Session State Management                     │
├─────────────────────────────────────────────────────────────────┤
│  messages_a: [{"role": "user", "content": "..."}, ...]         │
│  messages_b: [{"role": "assistant", "content": "..."}, ...]    │
└─────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Groq API Client                           │
├─────────────────────────────────────────────────────────────────┤
│  • Authentication via API Key                                  │
│  • Model Selection (llama, gemma, compound, deepseek)          │
│  • Streaming/Non-streaming responses                           │
│  • Parameter configuration                                     │
└─────────────────────────────────────────────────────────────────┘
```

## 🔄 Application Flow

```mermaid
graph TD
    A[User Opens App] --> B[Initialize Session State]
    B --> C[Display UI Components]
    C --> D{User Enters Message?}
    D -->|No| C
    D -->|Yes| E[Add Message to Both Queues]
    E --> F[Render Messages for Model A]
    E --> G[Render Messages for Model B]
    F --> H[Get Completion from Model A]
    G --> I[Get Completion from Model B]
    H --> J{Stream Mode?}
    I --> K{Stream Mode?}
    J -->|Yes| L[Stream Response A]
    J -->|No| M[Display Complete Response A]
    K -->|Yes| N[Stream Response B]
    K -->|No| O[Display Complete Response B]
    L --> P[Add Response to Session A]
    M --> P
    N --> Q[Add Response to Session B]
    O --> Q
    P --> C
    Q --> C
```

## 📋 Component Definitions

### Core Components

#### `handle_user_prompt(newPrompt)`
- **Purpose**: Adds user input to both model message queues
- **Parameters**: `newPrompt` (string) - User's input message
- **Functionality**: Appends user message to both `messages_a` and `messages_b` session state

#### `render_message(model)`
- **Purpose**: Displays chat messages for a specific model
- **Parameters**: `model` (string) - Model identifier ("model_a" or "model_b")
- **Functionality**: Iterates through session state messages and renders them using Streamlit chat components

#### `get_completion(model_name, model_key)`
- **Purpose**: Generates AI responses using Groq API
- **Parameters**: 
  - `model_name` (string) - Selected model name from dropdown
  - `model_key` (string) - Session state key ("a" or "b")
- **Functionality**: 
  - Checks for new user messages
  - Calls Groq API with configured parameters
  - Handles streaming and non-streaming responses
  - Updates session state with AI responses

### Session State Variables

| Variable | Type | Description |
|----------|------|-------------|
| `messages_a` | List[Dict] | Message history for Model A |
| `messages_b` | List[Dict] | Message history for Model B |

### UI Parameters

| Parameter | Type | Range | Default | Description |
|-----------|------|-------|---------|-------------|
| Temperature | Float | 0.0-1.0 | 0.5 | Controls response randomness |
| Max Tokens | Integer | 0-4096 | 1024 | Maximum response length |
| Stream | Boolean | - | True | Enable/disable streaming responses |
| JSON Mode | Boolean | - | False | Force JSON response format |
| Top P | Float | 0.0-1.0 | 1.0 | Nucleus sampling parameter |
| Stop Sequence | String | - | "100" | Custom stop sequence |

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8+
- Groq API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd multi_model_chatbot_playground_Python_Streamlit_Groq
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # or
   source .venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install streamlit groq
   ```

4. **Configure API key**
   - Create `.streamlit/secrets.toml` file
   - Add your Groq API key:
     ```toml
     GROQ_API_KEY = "your_actual_api_key_here"
     ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

## 🎯 Available Models

- **llama-3.1-8b-instant**: Fast Llama model for quick responses
- **gemma2-9b-it**: Google's Gemma model optimized for instruction following
- **groq/compound-mini**: Groq's compound model for balanced performance
- **deepseek-r1-distill-llama-70b**: DeepSeek's distilled large language model

## 🔧 Configuration

### Environment Variables
- `GROQ_API_KEY`: Your Groq API authentication key

### File Structure
```
multi_model_chatbot_playground_Python_Streamlit_Groq/
├── app.py                 # Main application file
├── .streamlit/
│   └── secrets.toml      # API key configuration
├── .venv/                # Virtual environment
└── README.md            # This documentation
```

## 🎨 Features

- **Side-by-side comparison**: Compare responses from two different models simultaneously
- **Real-time streaming**: Watch responses generate in real-time
- **Parameter control**: Adjust temperature, tokens, and other model parameters
- **Message history**: Maintain conversation context for both models
- **Responsive UI**: Clean, intuitive interface with bordered containers

## 🔍 Usage

1. **Select Models**: Choose different models for comparison using the dropdown menus
2. **Adjust Parameters**: Use the sidebar to configure model behavior
3. **Start Chatting**: Enter your message in the chat input at the bottom
4. **Compare Responses**: View and compare responses from both models side-by-side
5. **Continue Conversation**: Both models maintain conversation context

## 🛠️ Technical Details

- **Framework**: Streamlit for web interface
- **API**: Groq for AI model access
- **State Management**: Streamlit session state for message persistence
- **Streaming**: Real-time response display with chunked content
- **Error Handling**: Comprehensive exception handling for API calls

## 📝 License

This project is open source and available under the MIT License.