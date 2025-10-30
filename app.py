#!/usr/bin/env python3
"""
Challenge 12: XXE (XML External Entity) Injection
Points: 700
Flag: JCOECTF{xxe_f1l3_r34d_m4st3r_2024}
"""

from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
import os

app = Flask(__name__)

# Create flag file
FLAG = "JCOECTF{xxe_f1l3_r34d_m4st3r_2024}"
with open('/tmp/flag.txt', 'w') as f:
    f.write(FLAG)

@app.route('/')
def index():
    return '''
    <html><body style="font-family: monospace; padding: 40px;">
    <h1>🔍 XML Document Parser</h1>
    <p>Upload your XML documents for processing</p>
    
    <h2>Upload XML</h2>
    <form action="/parse" method="POST" enctype="multipart/form-data">
        <textarea name="xml" rows="15" cols="60" placeholder="Paste XML here..."></textarea><br><br>
        <button type="submit">Parse XML</button>
    </form>
    
    <h3>Example:</h3>
    <pre>&lt;?xml version="1.0"?&gt;
&lt;data&gt;
    &lt;name&gt;John&lt;/name&gt;
    &lt;message&gt;Hello World&lt;/message&gt;
&lt;/data&gt;</pre>
    
    <p><i>Hint: XML is powerful, maybe too powerful...</i></p>
    </body></html>
    '''

@app.route('/parse', methods=['POST'])
def parse():
    xml_data = request.form.get('xml', '')
    
    if not xml_data:
        return jsonify({'error': 'No XML provided'}), 400
    
    try:
        # Vulnerable XML parser (allows external entities!)
        parser = ET.XMLParser()
        root = ET.fromstring(xml_data.encode(), parser=parser)
        
        # Extract data
        result = {}
        for child in root:
            result[child.tag] = child.text
        
        return jsonify({
            'success': True,
            'parsed_data': result
        })
        
    except ET.ParseError as e:
        return jsonify({'error': f'XML Parse Error: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'error': f'Error: {str(e)}'}), 500

if __name__ == '__main__':
    print("[*] XXE Challenge running on port 9012")
    print("[*] Flag location: /tmp/flag.txt")
    app.run(host='0.0.0.0', port=9012, debug=False)
