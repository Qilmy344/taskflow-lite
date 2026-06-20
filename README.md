# TaskFlow Lite

A lightweight CLI task manager with priorities and deadlines.

## Features
- Add, edit, delete tasks
- Priority levels (P1-P4)
- Due date tracking
- Terminal UI dashboard
- JSON file storage

## Installation
```bash
pip install -r requirements.txt
python -m taskflow
```

## Usage
```bash
taskflow add "Fix bug #42" --priority 1 --due 2026-06-25
taskflow list --sort priority
taskflow done 3
taskflow stats
```

## License
MIT
