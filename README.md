# AI Agent Workflow — Resume Summary & Cover Letter Generator

An AI-powered workflow built with **LangGraph** and **LangChain** that reads a job description and automatically generates a tailored **resume summary** and a **professional cover letter** using Large Language Models (LLMs).

---

## Table of Contents

- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Data Flow](#data-flow)
- [Prerequisites](#prerequisites)
- [Setup & Installation](#setup--installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Output](#output)
- [Legacy Script](#legacy-script)
- [Customization](#customization)
- [Troubleshooting](#troubleshooting)
- [Tech Stack](#tech-stack)

---

## How It Works

The application defines a **two-step linear pipeline** using LangGraph's `StateGraph`:

1. **Step 1 — Generate Resume Summary**  
   The LLM reads the job description and extracts the key qualifications, experience, and skills the ideal candidate should have, phrased as a strong applicant's resume summary.

2. **Step 2 — Generate Cover Letter**  
   The LLM takes the resume summary from Step 1 and writes a professional, personalized cover letter tailored to the job.

Both steps are connected in a directed graph: `START → generate_resume_summary → generate_cover_letter → END`.

---

## Project Structure

```
.
├── app.py                          # Entry point — reads input, runs the graph, writes output
├── requirements.txt                # Python dependencies
├── workflow.py                     # Legacy monolithic version (duplicate, older API)
├── README.md                       # This file
│
├── config/
│   ├── settings.py                 # Environment variable loading & model names
│   └── llm.py                      # LLM client initialization (OpenRouter / Groq)
│
├── data/
│   └── job_description.txt         # Input file — paste the job posting here
│
├── graph/
│   ├── state.py                    # TypedDict defining the workflow state schema
│   └── workflow.py                 # LangGraph graph definition & compilation
│
├── nodes/
│   ├── resume_summary.py           # Node 1: calls LLM to generate resume summary
│   └── cover_letter.py             # Node 2: calls LLM to generate cover letter
│
├── prompts/
│   ├── resume_prompt.py            # Prompt template for resume summary
│   └── cover_prompt.py             # Prompt template for cover letter
│
└── output/
    └── cover_letter_content.txt    # Generated output file
```

---

## Data Flow

```
data/job_description.txt
        │
        ▼
┌─────────────────────────────────┐
│  generate_resume_summary node   │  ← LLM + resume_prompt
│  Output: resume_summary         │
└──────────┬──────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│  generate_cover_letter node     │  ← LLM + cover_prompt
│  Output: cover_letter           │
└──────────┬──────────────────────┘
           │
           ▼
output/cover_letter_content.txt
  ├── Resume Summary section
  └── Cover Letter section
```

### State Schema

The workflow state is a `TypedDict` with three keys:

| Key              | Type   | Description                          | Set By                     |
|------------------|--------|--------------------------------------|----------------------------|
| `job_description`| `str`  | Raw job posting text (input)         | `app.py` (from file)       |
| `resume_summary` | `str`  | Generated candidate profile summary  | `generate_resume_summary`  |
| `cover_letter`   | `str`  | Generated cover letter (output)      | `generate_cover_letter`    |

---

## Prerequisites

- **Python 3.10+**
- An API key from one of the supported LLM providers:
  - [OpenRouter](https://openrouter.ai/) (default — free tier available)
  - [Groq](https://groq.com/) (alternative — commented out)

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/pkumarjun/ai-agent-workflow.git
cd ai-agent-workflow
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate      # On macOS/Linux
# venv\Scripts\activate       # On Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the project root:

```bash
touch .env
```

Add your API keys:

```env
GROQ_API_KEY=gsk_your_groq_api_key_here
OPENROUTER_API_KEY=sk-or-v1_your_openrouter_key_here
```

> **Note**: The `.env` file is listed in `.gitignore` and will not be committed.

### 5. Add a job description

Edit `data/job_description.txt` and paste the job posting you want to target.

---

## Usage

Run the main entry point:

```bash
python app.py
```

You'll see progress output:

```
Step 1/2: Generating resume summary...
✓ Resume summary completed
Step 2/2: Generating cover letter...
✓ Cover letter completed
Output written to output/cover_letter_content.txt
```

Open the output file to view the results:

```bash
cat output/cover_letter_content.txt
```

---

## Configuration

### Switching LLM Providers

The project supports two LLM backends. The default is **OpenRouter** (using the free model `tencent/hy3:free`).

To switch to **Groq**, edit `config/llm.py`:

```python
# Comment out OpenRouter
# llm = ChatOpenAI(
#     api_key=OPENROUTER_API_KEY,
#     base_url="https://openrouter.ai/api/v1",
#     model=MODEL_NAME_OPEN_ROUTER,
#     http_client=client
# )

# Uncomment Groq
llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model=MODEL_NAME_GROQ,
    http_client=client
)
```

### Changing Models

Edit `config/settings.py` to change the model names:

```python
MODEL_NAME_GROQ = "llama-3.3-70b-versatile"       # Groq model
MODEL_NAME_OPEN_ROUTER = "tencent/hy3:free"        # OpenRouter model
```

---

## Output

The output file `output/cover_letter_content.txt` contains two sections:

```
=== Resume Summary ===

[Generated resume summary text]

================================================================================

=== Cover Letter ===

[Generated cover letter text]
```

---

## Legacy Script

The root-level `workflow.py` is an older, monolithic version of the same workflow. It:

- Contains all logic in a single file (no modular structure)
- Uses an older LangGraph API (`set_entry_point` / `set_finish_point`)
- Has a **hardcoded** job description instead of reading from a file
- Is kept for reference but **not** the recommended entry point

Use `app.py` instead.

---

## Customization

### Modifying Prompts

Edit the prompt templates in `prompts/` to change how the LLM behaves:

- **`prompts/resume_prompt.py`** — Controls how the resume summary is generated
- **`prompts/cover_prompt.py`** — Controls how the cover letter is written

For example, to make the cover letter more formal or to include specific instructions:

```python
def cover_letter_prompt(summary: str):
    return f"""
    You are a professional cover letter writer. Using the resume summary below,
    write a formal, compelling cover letter. Address the hiring manager directly,
    mention specific skills from the summary, and express enthusiasm for the role.

    Resume summary: {summary}
    """
```

### Adding New Nodes

To extend the workflow (e.g., add a "skill extraction" step):

1. Create a new node function in `nodes/`
2. Add the new field to the state schema in `graph/state.py`
3. Add the node and edges in `graph/workflow.py`

---

## Troubleshooting

| Problem | Likely Cause | Solution |
|---------|-------------|----------|
| `KeyError: 'GROQ_API_KEY'` | Missing `.env` file | Create `.env` with your API keys |
| `AuthenticationError` | Invalid API key | Verify your API key is correct and has credits |
| `FileNotFoundError: data/job_description.txt` | Missing input file | Create the file and paste a job description |
| `ModuleNotFoundError: langgraph` | Dependencies not installed | Run `pip install -r requirements.txt` |
| Cover letter has `[Company Name]` placeholders | Prompt lacks job-specific context | Enhance the prompt in `prompts/cover_prompt.py` to include more details |

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| [LangGraph](https://langchain-ai.github.io/langgraph/) | Workflow orchestration (state graph) |
| [LangChain](https://www.langchain.com/) | LLM abstraction & prompt handling |
| [OpenRouter](https://openrouter.ai/) | LLM API gateway (default provider) |
| [Groq](https://groq.com/) | Alternative LLM provider |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Environment variable management |
| [ChatOpenAI](https://python.langchain.com/docs/integrations/chat/openai/) | LangChain wrapper for OpenAI-compatible APIs |
| [ChatGroq](https://python.langchain.com/docs/integrations/chat/groq/) | LangChain wrapper for Groq |

---