# Multi-Task Text Utility

A Python utility for running text queries with OpenRouter API, including safety moderation and performance metrics tracking.

## Features

- Query processing with OpenRouter API (access to multiple LLM models)
- Input safety moderation
- Performance metrics tracking (latency, token usage, cost)
- JSON-formatted responses with confidence scores and actions

## Installation

1. Clone this repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the root directory with your OpenRouter API key:

```
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_API_URL=https://openrouter.ai/api/v1/chat/completions
MODEL=openai/gpt-4o-mini
COST_PER_1K=0.00015
HTTP_REFERER=https://your-app-url.com  # Optional
APP_NAME=Multi-Task Text Utility  # Optional
```

**Note:** You can use any model available on OpenRouter. Common models include:

- `openai/gpt-4o-mini`
- `openai/gpt-4o`
- `anthropic/claude-3.5-sonnet`
- `google/gemini-pro`
- And many more! See [OpenRouter Models](https://openrouter.ai/models) for the full list.

## Usage

### Command Line

Run the script directly:

```bash
python src/run_query.py
```

### As a Module

```python
from src.run_query import run_query

result = run_query("What is Python?")
print(result)
```

## Project Structure

```
multi-task-text-utility/
├── src/
│   ├── run_query.py      # Main query processing
│   └── safety.py         # Input moderation
├── tests/
│   └── test_core.py      # Unit tests
├── prompts/
│   └── main_prompt.txt   # System prompt template
├── metrics/
│   └── metrics.csv       # Performance metrics log
└── reports/
    └── PI_report_en.md   # Performance report
```

## Response Format

The utility returns JSON responses in the following format:

```json
{
  "answer": "...",
  "confidence": 0.0-1.0,
  "actions": ["..."]
}
```

## Metrics

Performance metrics are automatically logged to `metrics/metrics.csv` with the following columns:

- Timestamp
- Prompt tokens
- Completion tokens
- Total tokens
- Latency (ms)
- Cost

## Testing

Run tests with:

```bash
python -m pytest tests/
```

## License

MIT
