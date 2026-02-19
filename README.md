# Research Suite

This is a **consolidated AI suite** that combines multiple related projects into one comprehensive platform.

## 📦 Merged Projects

This suite includes functionality from multiple individual projects:

- ai-qa-system
- ai-knowledge-base
- ai-case-study
- ai-landing-page-builder
- ai-survey
- ai-survey-analysis
- ai-contract-draft
- ai-contract-review

## 🚀 Quick Start

```bash
cd /root/.openclaw/workspace/$(basename $PWD)
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```

## API Endpoints

See the main `app.py` for all available endpoints.

## Benefits

- **Reduced Duplication**: One codebase instead of multiple
- **Easier Maintenance**: Single point of update
- **Better Integration**: All features work together
- **Resource Efficient**: Fewer dependencies to manage
