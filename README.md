````md
# 📁 Repo Structure Analyzer

A simple Python utility that scans a project directory and generates a structured view of all files and folders. It is useful for sharing project architecture with AI tools, documentation, or team collaboration.

---

## 🚀 Features

- Recursively scans all folders and subfolders
- Includes all files (including `.env`)
- Ignores common unnecessary folders like `.venv`, `__pycache__`, `.git`
- Supports output in:
  - Human-readable tree format
  - JSON format (AI-friendly)

---

## ⚙️ Usage

### 1. Run the script

```bash
python main.py
````

---

### 2. Enter the root folder path

When prompted, provide the path of your project folder:

```
Enter the root folder path: /path/to/your/project
```

---

### 3. Choose output format

You will be asked to choose how you want the output:

```
Output format? (json / print): print
```

or

```
Output format? (json / print): json
```

---

## 📤 Example Output

### 📂 Tree Format (`print` option)

```
project/
  app/
    main.py
    utils.py
  config/
    settings.py
  .env
  requirements.txt
```

---

### 🧠 JSON Format (`json` option)

```json
{
  "project": {
    "app": {
      "__files__": [
        "main.py",
        "utils.py"
      ]
    },
    "config": {
      "__files__": [
        "settings.py"
      ]
    },
    "__files__": [
      ".env",
      "requirements.txt"
    ]
  }
}
```

---

## 📌 Notes

* `.venv`, `.git`, `__pycache__`, and `.idea` folders are ignored by default.
* You can modify ignored folders inside the script if needed.

---

## 💡 Use Case

* Sharing project structure with AI tools for debugging or analysis
* Documenting large codebases quickly
* Understanding unknown repositories
* Team onboarding and project overview

---

## 📜 License

MIT License — free to use and modify.

```
```
