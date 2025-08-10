# 🗂️ Virtual File System Web App (Flask)

A simple **Flask-based Virtual File System (VFS)** with:
- File & folder creation
- Content editing
- Append functionality
- Version history (like Git commits)
- Revert to any previous version
- JSON-based storage
- UI with HTML/CSS

---


## 🚀 Features
- **Create Files & Folders** in a hierarchical structure.
- **Edit Files** (overwrite mode) – replaces the previous content.
- **Append Mode** – adds content at the end without removing existing content.
- **View File History** – each edit/append is saved with a timestamp.
- **Revert** – roll back to any previous version.
- **Persistent Storage** in `data/` folder as JSON.
- Minimal HTML/CSS UI for easy interaction.

---

## 📂 Project Structure
```
project/
│
├── app.py                # Main Flask app
├── templates/            # HTML templates (Jinja2)
│   ├── index.html
│   ├── edit.html
│   ├── append.html
│   ├── view.html
│   └── history.html
│
├── static/               # CSS files (optional)
│
├── data/                 # JSON storage for files/folders
│   └── example.json
│
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

---

## ⚙️ Installation (Local)
1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/vfs-flask.git
   cd vfs-flask
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Mac/Linux
   venv\Scripts\activate         # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run locally**
   ```bash
   python app.py
   ```
   Open your browser and go to:  
   ```
   http://127.0.0.1:5000
   ```

---
## 🌐 Live Demo

You can access the deployed version of this project here:  
[**🔗 Click to View Project**][Virtual-file](https://virtual-file.onrender.com))  

---


## 💾 Data Persistence on Render
- The `data/` folder stores your VFS JSON files.
- Render's free tier **resets files on redeploy** — for permanent storage, use a database (e.g., PostgreSQL, MongoDB, or S3 bucket).

---

## 📜 Example Workflow
1. Create a folder `myfolder`.
2. Inside it, create a file `notes.txt` with content `"Hello"`.
3. Append `" World!"` → file now contains `"Hello World!"`.
4. Edit file with `"Updated Content"` → replaces everything.
5. View file history → choose any version to revert.

---


---

## 🙌 Acknowledgements
- Flask (Python Web Framework)
- Jinja2 (Templating)
- Render (Hosting)
