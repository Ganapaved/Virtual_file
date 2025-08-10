from flask import Flask, render_template, request, redirect, url_for
import json
import os
import datetime

app = Flask(__name__)
VFS_FILE = 'data/vfs.json'

# Load or initialize the virtual file system
def load_vfs():
    if os.path.exists(VFS_FILE):
        with open(VFS_FILE, 'r') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_vfs():
    with open(VFS_FILE, 'w') as f:
        json.dump(vfs_data, f, indent=4)

# Recursive helper to find node by name
def get_node_by_name(name, nodes=None):
    if nodes is None:
        nodes = vfs_data
    for node in nodes:
        if node['name'] == name:
            return node
        if node['type'] == 'folder':
            found = get_node_by_name(name, node.get('children', []))
            if found:
                return found
    return None

# Load initial data
vfs_data = load_vfs()

@app.route('/')
def index():
    return render_template('index.html', vfs_data=vfs_data)

@app.route('/create', methods=['POST'])
def create():
    name = request.form['name']
    content = request.form['content']
    parent_name = request.form.get('parent', '')

    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    node = {
        'type': 'file',
        'name': name,
        'versions': [{'timestamp':timestamp,'content' : content}]
    }

    if parent_name:
        parent = get_node_by_name(parent_name)
        if parent and parent['type'] == 'folder':
            parent.setdefault('children', []).append(node)
        else:
            print("[ERROR] Parent folder not found or invalid.")
            return redirect(url_for('index'))
    else:
        vfs_data.append(node)

    save_vfs()
    return redirect(url_for('index'))

@app.route('/create_folder', methods=['POST'])
def create_folder():
    name = request.form['name']
    parent_name = request.form.get('parent', '')

    folder = {
        'type': 'folder',
        'name': name,
        'children': []
    }

    if parent_name:
        parent = get_node_by_name(parent_name)
        if parent and parent['type'] == 'folder':
            parent.setdefault('children', []).append(folder)
        else:
            print("[ERROR] Parent folder not found or invalid.")
            return redirect(url_for('index'))
    else:
        vfs_data.append(folder)

    save_vfs()
    return redirect(url_for('index'))

@app.route('/view/<name>')
def view_file(name):
    node = get_node_by_name(name)
    if node and node['type'] == 'file':
        if node['versions'] and isinstance(node['versions'][-1], dict):
            latest = node['versions'][-1]
        else:
            latest = {"content": "", "timestamp": "N/A"}
        return render_template('view.html', name=name, content=latest.get('content', ''), timestamp=latest.get('timestamp', 'N/A'))
    return "File not found", 404

@app.route('/edit/<name>', methods=['POST'])
def edit(name):
    # name = request.form['name']
    new_content = request.form['content']
    node = get_node_by_name(name)
    if node and node['type'] == 'file':
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        node['versions'].append({'timestamp':timestamp,'content' : new_content})
        save_vfs()
    return redirect(url_for('view_file', name=name))


@app.route('/append/<name>',methods =['POST'])
def append(name):
    # name = request.form['name']
    new_content = request.form['content']
    node  = get_node_by_name(name)
    if node and node['type'] == 'file':
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        last_version = node['versions'][-1]['content'] if node['versions'] else ''
        combined_content =  new_content
        node['versions'].append({'timestamp':timestamp , 'content' : combined_content})
        save_vfs();
    return redirect(url_for('view_file', name=name))



@app.route('/history/<name>')
def history(name):
    node = get_node_by_name(name)
    if node and node['type'] == 'file':
        return render_template('history.html', name=name, versions=node['versions'])
    return "File not found", 404



@app.route('/revert/<name>/<int:index>', methods=['POST'])
def revert(name, index):
    node = get_node_by_name(name)
    if node and node['type'] == 'file':
        print("namaste enterred")
        if 0 <= index < len(node['versions']):
            print("namaste entered through second")
            timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            reverted_content = node['versions'][index]['content']
            node['versions'].append({'timestamp': timestamp, 'content': reverted_content})
            save_vfs()
            return redirect(url_for('view_file', name=name))
    return "Invalid version index", 400




if __name__ == '__main__':
    app.run(host='0.0.0.0' , port=5000)
