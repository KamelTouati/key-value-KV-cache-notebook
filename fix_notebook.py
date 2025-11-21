import json

# Read the notebook
with open('kv_cache.ipynb', 'r', encoding='utf-8') as f:
    notebook = json.load(f)

# Check if widgets metadata exists
if 'widgets' in notebook['metadata']:
    widgets = notebook['metadata']['widgets']
    
    # If there's widget state but no top-level 'state' key, restructure it
    if 'application/vnd.jupyter.widget-state+json' in widgets:
        widget_state = widgets['application/vnd.jupyter.widget-state+json']
        
        # GitHub expects the structure to have a 'state' key
        # Move the widget data under 'state' if it's not already there
        if 'state' not in widget_state:
            # Create the proper structure
            widgets['application/vnd.jupyter.widget-state+json'] = {
                'state': widget_state,
                'version_major': 2,
                'version_minor': 0
            }
            
            print("Fixed widget metadata structure")
        else:
            print("Widget metadata already has 'state' key")
    else:
        print("No widget state found")
else:
    print("No widgets metadata found")

# Write the fixed notebook
with open('kv_cache.ipynb', 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=2)

print("Notebook saved successfully!")
