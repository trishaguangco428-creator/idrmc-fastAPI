---

## Quick Start
```bash
# 1. Clone the repo
git clone https://github.com/trishaguangco428-creator/idrmc-fastAPI.git
cd idrmc-fastAPI

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
uvicorn main:app --reload --port 8001
```
Server runs at: **http://127.0.0.1:8001**

---

## Running FastAPI

### Development (with auto-reload)
```bash
uvicorn main:app --reload --port 8001
```

### Production (no reload)
```bash
uvicorn main:app --port 8001
```

### Run on all network interfaces (for mobile access)
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8001
```

### Test if server is running
Open browser and go to:
