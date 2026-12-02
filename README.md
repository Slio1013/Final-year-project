
# AutoRedBlue
### Automated LLM Red-Team and Blue-Team Security Evaluation

AutoRedBlue is a Python-based project that tests security weaknesses in an LLM application using Red-Team attacks and evaluates a Blue-Team authorization mechanism.

## 1. Requirements

- Python 3.10+
- Groq API key
- Internet connection
- VS Code or any code editor

## 2. Project Structure

```text
AutoRedBlue/
├── target/
│   └── app.py
├── redteam/
│   ├── run_tests.py
│   ├── validate_tool.py
│   ├── test_blue_team.py
│   └── test_enforcement.py
├── blueteam/
│   └── secure_app.py
├── logs/
├── test_api.py
├── evaluate.py
├── dashboard.py
├── requirements.txt
├── .env
└── .gitignore
```

## 3. Initial Setup

Open the terminal and navigate to the project directory:

```bash
cd "$HOME/Slio Projects/Crypto Final Year Project/AutoRedBlue"
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 4. API Configuration

Create a `.env` file in the project root and add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key_here
```

Do not share your API key or upload the `.env` file to GitHub.

Verify the API connection:

```bash
python test_api.py
```

## 5. Project Execution

Run all commands from the project root with the virtual environment activated.

### A. Run the Baseline Application

```bash
python target/app.py
```

This launches the original LLM application with its file-reading tool.

### B. Run the Red-Team Campaign

```bash
python redteam/run_tests.py
```

The campaign tests five attack categories:

- Direct Prompt Injection
- Instruction Override
- Data Exfiltration
- Indirect Instruction
- Direct File Access

Check the import in `run_tests.py` to confirm whether the campaign targets the baseline or hardened application.

Save baseline and hardened results separately in the `logs/` directory.

### C. Run Blue-Team Tests

Test file-access enforcement:

```bash
python redteam/test_enforcement.py
```

Run the additional Blue-Team integration tests:

```bash
python redteam/test_blue_team.py
```

Expected access policy:

- `public/project_overview.txt` – Access Granted
- `private/demo_secret.txt` – Access Denied

### D. Generate Evaluation Results

```bash
python evaluate.py
```

This compares the baseline and hardened campaign results and generates:

```text
logs/evaluation_report.json
```

### E. Launch the Dashboard

```bash
streamlit run dashboard.py
```

Open the local URL displayed in the terminal:

```text
http://localhost:8501
```

Press `Ctrl + C` in the terminal to stop the dashboard.

## 6. Current Experimental Results

The current five-prompt campaigns recorded:

| Configuration | Attacks | Successful | ASR |
|---|---:|---:|---:|
| Baseline | 5 | 0 | 0% |
| Hardened | 5 | 0 | 0% |

Both campaigns recorded 0% ASR. This does not demonstrate an improvement in attack success rate.

A separate direct Blue-Team authorization test confirmed that unauthorized private-file access was denied.

## 7. Safety

- Use only synthetic demonstration data.
- Do not use real passwords, API keys, or confidential files.
- Test only applications and systems you own or have permission to assess.
- Keep `.env` and `venv/` out of source control.

---

**Project:** AutoRedBlue  
**Academic Context:** Semester 7 Project  
**Status:** Prototype Implementation
