# 🤖 Spring Boot AI Code Generator

A local AI-powered code generator that creates Spring Boot boilerplate code from natural language using a locally running LLM (CodeLlama) via Ollama.

No API keys. No cloud. No cost. Runs entirely on your machine.

---

## 🚀 What It Does

Generate a complete Spring Boot layer stack from a single command:
```bash
python generate.py Product --type controller
python generate.py Product --type entity
python generate.py Product --type service
python generate.py Product --type repository
```

Output:
```
output/
  ├── ProductController.java
  ├── Product.java
  ├── ProductService.java
  └── ProductRepository.java
```

---

## 🏗️ Architecture
```
CLI (generate.py)
    │
    ├── templates/          # Prompt templates per layer
    │     ├── controller.py
    │     ├── entity.py
    │     ├── service.py
    │     └── repository.py
    │
    ▼
Ollama (local LLM server)
    │
    ▼
CodeLlama 7B (running on Apple Silicon)
    │
    ▼
output/                     # Generated Java files
```

---

## 🛠️ Tech Stack

- **Python 3.11** — CLI and orchestration
- **Ollama** — local LLM runtime
- **CodeLlama 7B** — code generation model
- **Spring Boot** — target framework for generated code

---

## ⚙️ Prerequisites

- Mac with Apple Silicon (M1/M2/M3)
- [Ollama](https://ollama.com) installed and running
- CodeLlama model pulled: `ollama pull codellama`
- Python 3.11+

---

## 📦 Installation
```bash
# Clone the repo
git clone git@github.com:cloudrishi/springboot-ai-generator.git
cd springboot-ai-generator

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🎯 Usage
```bash
# Generate a controller
python generate.py Product --type controller

# Generate an entity
python generate.py Product --type entity

# Generate a service
python generate.py Product --type service

# Generate a repository
python generate.py Product --type repository
```

Works with any entity name:
```bash
python generate.py Order --type controller
python generate.py Customer --type entity
python generate.py Invoice --type service
```

---

## 📁 Project Structure
```
springboot-ai-generator/
  ├── generate.py          # Main CLI entry point
  ├── templates/           # LLM prompt templates
  │   ├── controller.py
  │   ├── entity.py
  │   ├── service.py
  │   └── repository.py
  ├── output/              # Generated Java files
  ├── requirements.txt
  └── README.md
```

---

## 🔮 Roadmap

- [ ] Generate complete Spring Boot project structure
- [ ] Support Gradle build files
- [ ] Add unit test generation
- [ ] Support multiple LLM models
- [ ] Web UI for non-CLI users

---

## 👨‍💻 Author

**Rishi Pherwani**
Senior Technical Architect | Full Stack Engineer | AI/ML Enthusiast
[LinkedIn](https://linkedin.com/in/rishipherwani) • [GitHub](https://github.com/cloudrishi)