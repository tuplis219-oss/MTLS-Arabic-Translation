# MTLS Arabic Translation - Setup Guide

## Quick Start

### Step 1: Install Python
Download Python 3.12+ from https://www.python.org

### Step 2: Install dependencies
```
pip install requests
```

### Step 3: Set API key
Create `.env` file or set environment variable:
```
set MTLS_API_KEY=your_api_key_here
```

### Step 4: Run translation
```
python batch_translate.py
```

## Files
- `AR/` - Arabic translation modules
- `batch_translate.py` - Batch translate all novels
- `translate_concurrent.py` - Translate single novel
- `.env.example` - API key template
