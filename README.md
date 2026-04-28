# 🤖 LangGraph Resume Analyzer & Generator Agent

An end-to-end **Agentic AI** project built with **LangGraph** + **GPT-4o-mini**.
The agent runs a multi-node state machine pipeline that:

1. 🔍 **Parses** your resume into structured data
2. 📊 **Scores** it against a job description (ATS simulation)
3. 🔎 **Identifies** skill gaps & missing keywords
4. ✍️  **Rewrites** and improves your resume
5. 📝 **Generates** a tailored cover letter

---

## 🏗️ Project Structure

```
langgraph-resume-agent/
├── main.py                          # ← Entry point
├── requirements.txt
├── .env.example                     # ← Copy to .env
│
├── agents/
│   └── resume_agent.py              # LangGraph state machine
│
├── tools/
│   └── resume_tools.py              # LLM-powered tool functions
│
├── utils/
│   └── helpers.py                   # Save outputs, pretty-print
│
├── data/
│   └── sample_resumes/
│       ├── sample_resume.txt        # Test resume
│       └── sample_job_description.txt
│
└── outputs/                         # Generated files saved here
```

---

## ⚙️ Architecture — LangGraph Flow

```
[START]
   │
   ▼
┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────────┐
│  parse   │────▶│  score   │────▶│  gaps    │────▶│ improve  │────▶│ cover_letter │──▶ [END]
└──────────┘     └──────────┘     └──────────┘     └──────────┘     └──────────────┘
     │                │                 │                │                  │
     └────────────────┴─────────────────┴────────────────┴──────────────────┘
                                   ▼ (any error)
                               [error node] ──▶ [END]
```

Each box is a **LangGraph Node** — an independent agent step with its own LLM prompt.

---

## 🚀 Setup & Run in VS Code

### Step 1 — Open project in VS Code

```bash
# Clone or download the project, then open it:
code langgraph-resume-agent
```

### Step 2 — Open the VS Code Terminal

```
Menu → Terminal → New Terminal   (or Ctrl + ` )
```

### Step 3 — Create a Python virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

> ✅ You should see `(venv)` at the start of your terminal prompt.

### Step 4 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5 — Set your OpenAI API key

```bash
# Copy the example env file
cp .env.example .env
```

Now open `.env` in VS Code and replace the placeholder:

```env
OPENAI_API_KEY=sk-your-real-openai-key-here
```

> 🔑 Get your key from: https://platform.openai.com/api-keys

### Step 6 — Run with sample data

```bash
python main.py
```

### Step 7 — Run with your own resume

```bash
python main.py --resume path/to/your_resume.txt --jd path/to/job_description.txt
```

### Step 8 — Run and save outputs to file

```bash
python main.py --save
```

> Outputs are saved to the `outputs/` folder as `.txt` and `.json` files.

---

## 🔧 VS Code Recommended Extensions

Install these for the best experience:

| Extension | ID |
|-----------|-----|
| Python | `ms-python.python` |
| Pylance | `ms-python.vscode-pylance` |
| Python Debugger | `ms-python.debugpy` |
| dotenv | `mikestead.dotenv` |

```bash
# Install all at once from terminal:
code --install-extension ms-python.python
code --install-extension ms-python.vscode-pylance
code --install-extension mikestead.dotenv
```

---

## 🐛 Debug in VS Code (with breakpoints)

Create `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Run Resume Agent",
      "type": "debugpy",
      "request": "launch",
      "program": "${workspaceFolder}/main.py",
      "args": ["--save"],
      "console": "integratedTerminal",
      "justMyCode": true
    }
  ]
}
```

Then press **F5** to run with full debugging support.

---

## 📊 Enable LangSmith Tracing (Optional — Free)

LangSmith lets you visualize every node in the graph visually.

1. Sign up free at https://smith.langchain.com
2. Create a project called `resume-agent`
3. Copy your API key and update `.env`:

```env
OPENAI_API_KEY=sk-...
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=lsv2_your_key_here
LANGCHAIN_PROJECT=resume-agent
```

4. Run the agent — traces appear in LangSmith dashboard automatically ✅

---

## 🧪 Run Individual Tests

```bash
# Test only the parse step (quick sanity check)
python -c "
import sys; sys.path.insert(0, '.')
from langchain_openai import ChatOpenAI
from tools.resume_tools import extract_resume_info
llm = ChatOpenAI(model='gpt-4o-mini')
result = extract_resume_info(llm, open('data/sample_resumes/sample_resume.txt').read())
import json; print(json.dumps(result, indent=2))
"
```

---

## 📦 All pip commands (reference)

```bash
# Install all packages
pip install -r requirements.txt

# Install individually
pip install langgraph
pip install langchain
pip install langchain-openai
pip install langchain-core
pip install openai
pip install python-dotenv

# Check installed versions
pip show langgraph langchain langchain-openai

# Freeze current packages
pip freeze > requirements.txt

# Upgrade a package
pip install --upgrade langgraph

# Deactivate virtual environment
deactivate
```

---

## 💡 How it works — Key Concepts

| Concept | What it does |
|---------|-------------|
| `StateGraph` | LangGraph's main class — defines nodes + edges |
| `ResumeState` | TypedDict that flows through every node |
| `add_node()` | Registers each agent step as a node |
| `add_conditional_edges()` | Routes between nodes based on state |
| `set_entry_point()` | First node to run |
| `graph.compile()` | Compiles graph into a runnable app |
| `app.invoke()` | Runs the full pipeline end-to-end |

---

## 🛠️ Customization

**Use a different model** — edit `agents/resume_agent.py`:
```python
llm = ChatOpenAI(model="gpt-4o", temperature=0.3)   # More powerful
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.3)  # Cheaper
```

**Add a new node** — e.g. LinkedIn summary generator:
```python
# 1. Add function in tools/resume_tools.py
def generate_linkedin_summary(llm, parsed_resume, job_description): ...

# 2. Add node in agents/resume_agent.py
graph.add_node("linkedin", linkedin_node)

# 3. Wire it into the graph
graph.add_conditional_edges("cover_letter", should_continue, {"linkedin": "linkedin", END: END})
```

---

## ❓ Troubleshooting

| Problem | Fix |
|---------|-----|
| `ModuleNotFoundError: langgraph` | Run `pip install -r requirements.txt` inside venv |
| `AuthenticationError` | Check your `OPENAI_API_KEY` in `.env` |
| `(venv)` not showing | Run the activate command again (Step 3) |
| VS Code not using venv Python | `Ctrl+Shift+P` → "Python: Select Interpreter" → pick `venv` |
| JSON parse error | Re-run — GPT occasionally returns malformed JSON, retry fixes it |

---

## 📄 License

MIT — free to use, modify, and distribute.
