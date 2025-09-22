# derrick_aidedji_todo

Replicated To-Do app in my own development environment.

## Development Stack (Evidence)

- **IDE:** Visual Studio Code 1.95.3  
- **Python:** 3.12.1  
- **pip:** 25.2.0  
- **Virtual environment:** `.venv` (activated from project root)  
- **OS:** Windows 11 Pro  


**Interpreter path (`where python`):**


**Installed packages:**  
See `requirements.txt`

## How to run
```bash
python -m venv .venv
.\.venv\Scripts\Activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
