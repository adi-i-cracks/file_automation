# 📁 File Organizer Bot

A Python automation tool that automatically organizes cluttered folders by sorting files based on **type**, **date**, or **keyword** — with full logging and a dry-run preview mode.

---

## 🚀 Features

| Feature | Description |
|---|---|
| **Sort by Type** | Moves files into folders: Images, Documents, Videos, Audio, Code, Archives, Data, Others |
| **Sort by Date** | Organizes files into `YYYY/Month` folders based on last modified date |
| **Sort by Keyword** | Groups files by keywords found in their filename |
| **Dry Run Mode** | Preview what will happen — without moving any files |
| **Auto Logging** | Every action is saved to a timestamped log file |
| **Safe Overwrite** | Never overwrites — appends timestamp if filename already exists |

---

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **Libraries:** `os`, `shutil`, `logging`, `argparse`, `pathlib`, `datetime` *(all built-in — no installs needed)*

---

## 📦 How to Run

### Sort by File Type (default)
```bash
python organizer.py /path/to/messy/folder
```

### Sort by Date
```bash
python organizer.py /path/to/folder --mode date
```

### Sort by Keyword
```bash
python organizer.py /path/to/folder --mode keyword --keywords invoice report budget
```

### Preview Without Moving (Dry Run)
```bash
python organizer.py /path/to/folder --dry-run
```

### Custom Output Folder
```bash
python organizer.py /path/to/folder --output /path/to/output
```

---

## 📂 Output Structure Example

**Before:**
```
Downloads/
├── photo1.jpg
├── resume.pdf
├── notes.txt
├── project.py
├── video.mp4
```

**After (Sort by Type):**
```
Downloads/Organized/
├── Images/       → photo1.jpg
├── Documents/    → resume.pdf, notes.txt
├── Code/         → project.py
├── Videos/       → video.mp4
```

---

## 📋 Log Sample

```
10:32:01  [INFO]  FILE ORGANIZER BOT 🤖
10:32:01  [INFO]  Mode: TYPE
10:32:01  [INFO]  Moved: photo1.jpg → Images/
10:32:01  [INFO]  Moved: resume.pdf → Documents/
10:32:01  [INFO]  Summary — Images: 1, Documents: 2, Code: 1
```

---

## 💡 Real-World Use Case

In corporate IT environments (like Nestlé), shared drives often accumulate thousands of unorganized files. This bot can automate the cleanup — saving hours of manual sorting weekly.

---

## 👤 Author

**ADITYA GOND** — 2nd Year B.Tech CSE Student, Quantum University  
GitHub: (https://github.com/adi-i-cracks) | Email: adityagond40020@gmail.com
