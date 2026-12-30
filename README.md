# 🐍 Python modules · 42 Madrid

After learning C, these modules are my way into Python at 42: from the first `print` to abstract classes, design patterns and real packages. Every exercise follows `flake8` and uses type hints checked with `mypy`.

---

## 📚 Modules
| Module | Topics |
|---|---|
| [Python 00](Python00) | Functions, input, loops and recursion |
| [Python 01](Python01) | Classes, encapsulation and inheritance |
| [Python 02](Python02) | Exceptions, custom errors and `finally` |
| [Python 03](Python03) | Lists, tuples, sets, dictionaries, generators and comprehensions |
| [Python 04](Python04) | Files, standard streams and the `with` statement |
| [Python 05](Python05) | Virtual environments, dependencies, `.env` files, packages and circular imports |
| [Python 06](Python06) | Abstract classes, polymorphism, protocols, abstract factory and strategy patterns |
| [Python 09](Python09) | Data validation with Pydantic: models, constraints and custom rules |

---

## ▶️ How to run an exercise
Python 3.10 or newer.

```bash
python3 Python03/ex1/ft_score_analytics.py 1500 2300 1800
cd Python06 && python3 tournament.py
```

Python 09 needs Pydantic, inside a virtual environment:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install pydantic
python3 Python09/ex1/alien_contact.py
```

Some scripts fail **on purpose**, because the subject asks for it: `ft_alembic_1.py` shows a hidden function and `ft_kaboom_1.py` shows a circular import.

---

## ➡️ What came next
- [A-Maze-ing](https://github.com/AlisonCamelo/Ama.zing) · a maze generator in Python, 100/100

---
Alison Camelo · [GitHub](https://github.com/AlisonCamelo) · [LinkedIn](https://www.linkedin.com/in/alisoncamelo/)
