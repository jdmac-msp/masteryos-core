# MasteryOS Core

Universal infrastructure package for multi-tenant expert AI systems.

## Features

- **Database Layer**: Supabase integration with connection pooling
- **LLM Integration**: OpenAI client with structured output support
- **Authentication**: JWT-based auth with token management
- **API Utilities**: Standardized response formats and error handling
- **Middleware**: Reusable FastAPI middleware components

## Installation

```bash
pip install masteryos-core
```

## Usage

```python
from masteryos_core.database import get_supabase_client
from masteryos_core.llm import OpenAIClient
from masteryos_core.auth import verify_jwt_token

# Initialize services
db = get_supabase_client()
llm = OpenAIClient()
```

## Development

```bash
pip install -e ".[dev]"
pytest
```

## Architecture

This package provides the foundational layer for MasteryOS expert systems:
- Tenant isolation and management
- Shared authentication and authorization
- Unified LLM interface
- Database abstraction

## License

MIT
