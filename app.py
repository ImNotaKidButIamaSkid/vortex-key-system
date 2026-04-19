from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
KEYS_FILE = "keys.json"

if not os.path.exists(KEYS_FILE):
    with open(KEYS_FILE, "w") as f:
        json.dump({}, f)

@app.route('/check', methods=['POST'])
def check_key():
    try:
        data = request.get_json()
        key = data.get("key")
        
        if not key:
            return jsonify({"valid": False, "error": "No key provided"})
        
        with open(KEYS_FILE, "r") as f:
            keys = json.load(f)
        
        if key in keys and not keys[key].get("used", False):
            keys[key]["used"] = True
            with open(KEYS_FILE, "w") as f:
                json.dump(keys, f, indent=4)
            return jsonify({"valid": True})
        else:
            return jsonify({"valid": False, "error": "Key invalid or already used"})
    except:
        return jsonify({"valid": False, "error": "Server error"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
