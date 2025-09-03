# circuit_analyzer.py
from flask import Flask, render_template_string, request, jsonify
import itertools

app = Flask(__name__)

# HTML Template
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Analizador de Circuitos Lógicos</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
        }

        h1 {
            text-align: center;
            color: #2c3e50;
            margin-bottom: 30px;
            font-size: 2.5rem;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
        }

        .tabs {
            display: flex;
            margin-bottom: 30px;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
        }

        .tab {
            flex: 1;
            padding: 15px 20px;
            background: #ecf0f1;
            border: none;
            cursor: pointer;
            font-size: 16px;
            font-weight: bold;
            transition: all 0.3s ease;
            color: #2c3e50;
        }

        .tab.active {
            background: linear-gradient(135deg, #3498db, #2980b9);
            color: white;
            transform: translateY(-2px);
        }

        .tab:hover:not(.active) {
            background: #d5dbdb;
            transform: translateY(-1px);
        }

        .tab-content {
            display: none;
        }

        .tab-content.active {
            display: block;
            animation: fadeIn 0.3s ease;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .input-section {
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
            margin-bottom: 25px;
            box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.05);
        }

        .input-group {
            margin-bottom: 20px;
        }

        label {
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
            color: #2c3e50;
            font-size: 14px;
        }

        input, textarea, select {
            width: 100%;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 8px;
            font-size: 14px;
            transition: all 0.3s ease;
        }

        input:focus, textarea:focus, select:focus {
            outline: none;
            border-color: #3498db;
            box-shadow: 0 0 10px rgba(52, 152, 219, 0.2);
        }

        textarea {
            resize: vertical;
            min-height: 80px;
            font-family: 'Courier New', monospace;
        }

        .btn {
            background: linear-gradient(135deg, #3498db, #2980b9);
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 8px;
            cursor: pointer;
            font-size: 14px;
            font-weight: bold;
            transition: all 0.3s ease;
            margin-right: 10px;
            margin-bottom: 10px;
        }

        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(52, 152, 219, 0.4);
        }

        .btn-secondary {
            background: linear-gradient(135deg, #95a5a6, #7f8c8d);
        }

        .btn-danger {
            background: linear-gradient(135deg, #e74c3c, #c0392b);
        }

        .btn-success {
            background: linear-gradient(135deg, #27ae60, #229954);
        }

        .gate-builder {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 25px;
            margin-bottom: 25px;
        }

        .gate-list {
            background: white;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
        }

        .gate-item {
            background: #f8f9fa;
            padding: 12px;
            border-radius: 8px;
            margin-bottom: 10px;
            border-left: 4px solid #3498db;
            font-family: 'Courier New', monospace;
            font-size: 13px;
        }

        .truth-table {
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
            margin-top: 25px;
        }

        .truth-table h3 {
            background: linear-gradient(135deg, #2c3e50, #34495e);
            color: white;
            padding: 15px 20px;
            margin: 0;
            font-size: 1.2rem;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            font-family: 'Courier New', monospace;
        }

        th, td {
            padding: 12px 15px;
            text-align: center;
            border-bottom: 1px solid #ecf0f1;
            font-size: 14px;
        }

        th {
            background: #3498db;
            color: white;
            font-weight: bold;
        }

        tr:nth-child(even) {
            background: #f8f9fa;
        }

        tr:hover {
            background: #e3f2fd;
        }

        .output-col {
            background: #e8f5e8 !important;
            font-weight: bold;
            color: #27ae60;
        }

        .help-text {
            background: #fff3cd;
            border: 1px solid #ffeaa7;
            color: #856404;
            padding: 12px;
            border-radius: 8px;
            margin-bottom: 15px;
            font-size: 13px;
            line-height: 1.4;
        }

        .add-gate-form {
            background: #e8f4f8;
            padding: 20px;
            border-radius: 12px;
            border: 2px dashed #3498db;
        }

        .form-row {
            display: grid;
            grid-template-columns: 1fr 1fr 1fr auto;
            gap: 15px;
            align-items: end;
            margin-bottom: 15px;
        }

        .loading {
            text-align: center;
            padding: 20px;
            color: #7f8c8d;
        }

        @media (max-width: 768px) {
            .gate-builder {
                grid-template-columns: 1fr;
            }
            
            .form-row {
                grid-template-columns: 1fr;
            }
            
            .tabs {
                flex-direction: column;
            }
            
            h1 {
                font-size: 2rem;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔌 Analizador de Circuitos Lógicos - Python Flask</h1>
        
        <div class="tabs">
            <button class="tab active" onclick="switchTab('equation')">Ecuación Lógica</button>
            <button class="tab" onclick="switchTab('circuit')">Constructor de Circuitos</button>
        </div>

        <!-- Pestaña de Ecuación -->
        <div id="equation-tab" class="tab-content active">
            <div class="input-section">
                <div class="help-text">
                    <strong>Operadores disponibles:</strong> AND (&, and), OR (|, or), NOT (!, not), XOR (^, xor)<br>
                    <strong>Ejemplo:</strong> (A and B) or (not C xor D)
                </div>
                
                <div class="input-group">
                    <label for="variables">Variables (separadas por comas):</label>
                    <input type="text" id="variables" placeholder="A, B, C, D" value="A, B, C, D">
                </div>
                
                <div class="input-group">
                    <label for="equation">Ecuación Lógica:</label>
                    <textarea id="equation" placeholder="Ingresa tu ecuación lógica aquí...">(not A and not B) or ((not (A and B)) and (C xor D))</textarea>
                </div>
                
                <button class="btn btn-success" onclick="analyzeEquation()">📊 Generar Tabla de Verdad</button>
                <button class="btn btn-secondary" onclick="clearEquation()">🗑️ Limpiar</button>
            </div>
        </div>

        <!-- Pestaña de Constructor -->
        <div id="circuit-tab" class="tab-content">
            <div class="input-section">
                <div class="help-text">
                    <strong>Instrucciones:</strong> Define las entradas, añade compuertas paso a paso y especifica la salida final.
                </div>
                
                <div class="input-group">
                    <label for="circuit-inputs">Variables de entrada (separadas por comas):</label>
                    <input type="text" id="circuit-inputs" placeholder="A, B, C, D" value="A, B, C, D">
                </div>
                
                <div class="gate-builder">
                    <div>
                        <h3>➕ Añadir Compuerta</h3>
                        <div class="add-gate-form">
                            <div class="form-row">
                                <div>
                                    <label>Salida:</label>
                                    <input type="text" id="gate-output" placeholder="X1">
                                </div>
                                <div>
                                    <label>Tipo:</label>
                                    <select id="gate-type">
                                        <option value="AND">AND</option>
                                        <option value="OR">OR</option>
                                        <option value="NOT">NOT</option>
                                        <option value="NAND">NAND</option>
                                        <option value="NOR">NOR</option>
                                        <option value="XOR">XOR</option>
                                        <option value="XNOR">XNOR</option>
                                    </select>
                                </div>
                                <div>
                                    <label>Entradas:</label>
                                    <input type="text" id="gate-inputs" placeholder="A, B">
                                </div>
                                <div>
                                    <button class="btn" onclick="addGate()">➕</button>
                                </div>
                            </div>
                        </div>
                        
                        <div class="input-group" style="margin-top: 20px;">
                            <label for="final-output">Salida Final:</label>
                            <input type="text" id="final-output" placeholder="F" value="F">
                        </div>
                        
                        <button class="btn btn-success" onclick="analyzeCircuit()">📊 Generar Tabla</button>
                        <button class="btn btn-secondary" onclick="clearCircuit()">🗑️ Limpiar Todo</button>
                        <button class="btn" onclick="loadExample()">📋 Cargar Ejemplo</button>
                    </div>
                    
                    <div>
                        <h3>🔧 Compuertas Definidas</h3>
                        <div class="gate-list" id="gates-list">
                            <div class="gate-item">No hay compuertas definidas</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Tabla de Verdad -->
        <div id="truth-table-container"></div>
    </div>

    <script>
        let gates = [];
        
        function switchTab(tabName) {
            document.querySelectorAll('.tab-content').forEach(content => {
                content.classList.remove('active');
            });
            
            document.querySelectorAll('.tab').forEach(tab => {
                tab.classList.remove('active');
            });
            
            document.getElementById(tabName + '-tab').classList.add('active');
            event.target.classList.add('active');
        }
        
        async function analyzeEquation() {
            const variables = document.getElementById('variables').value.trim();
            const equation = document.getElementById('equation').value.trim();
            
            if (!variables || !equation) {
                alert('Por favor, ingresa las variables y la ecuación.');
                return;
            }
            
            document.getElementById('truth-table-container').innerHTML = '<div class="loading">⏳ Generando tabla de verdad...</div>';
            
            try {
                const response = await fetch('/analyze_equation', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        variables: variables,
                        equation: equation
                    })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    displayTruthTable(data.table, data.variables, 'Ecuación Lógica');
                } else {
                    alert('Error: ' + data.error);
                    document.getElementById('truth-table-container').innerHTML = '';
                }
            } catch (error) {
                alert('Error de conexión: ' + error.message);
                document.getElementById('truth-table-container').innerHTML = '';
            }
        }
        
        async function analyzeCircuit() {
            const inputVars = document.getElementById('circuit-inputs').value.trim();
            const finalOutput = document.getElementById('final-output').value.trim();
            
            if (!inputVars || !finalOutput || gates.length === 0) {
                alert('Por favor, define las variables de entrada, añade compuertas y especifica la salida final.');
                return;
            }
            
            document.getElementById('truth-table-container').innerHTML = '<div class="loading">⏳ Analizando circuito...</div>';
            
            try {
                const response = await fetch('/analyze_circuit', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        input_vars: inputVars,
                        gates: gates,
                        final_output: finalOutput
                    })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    displayCircuitTable(data.table, data.input_vars, data.gate_outputs, data.final_output);
                } else {
                    alert('Error: ' + data.error);
                    document.getElementById('truth-table-container').innerHTML = '';
                }
            } catch (error) {
                alert('Error de conexión: ' + error.message);
                document.getElementById('truth-table-container').innerHTML = '';
            }
        }
        
        function displayTruthTable(table, variables, title) {
            let html = `
                <div class="truth-table">
                    <h3>📊 Tabla de Verdad - ${title}</h3>
                    <table>
                        <thead>
                            <tr>
                                ${variables.map(v => `<th>${v}</th>`).join('')}
                                <th class="output-col">F</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${table.map(row => `
                                <tr>
                                    ${row.inputs.map(val => `<td>${val}</td>`).join('')}
                                    <td class="output-col">${row.output}</td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
            document.getElementById('truth-table-container').innerHTML = html;
        }
        
        function displayCircuitTable(table, inputVars, gateOutputs, finalOutput) {
            let html = `
                <div class="truth-table">
                    <h3>📊 Tabla de Verdad del Circuito</h3>
                    <table>
                        <thead>
                            <tr>
                                ${inputVars.map(v => `<th>${v}</th>`).join('')}
                                ${gateOutputs.map(g => `<th>${g}</th>`).join('')}
                                <th class="output-col">${finalOutput}</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${table.map(row => `
                                <tr>
                                    ${row.inputs.map(val => `<td>${val}</td>`).join('')}
                                    ${row.gates.map(val => `<td>${val}</td>`).join('')}
                                    <td class="output-col">${row.final}</td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
            document.getElementById('truth-table-container').innerHTML = html;
        }
        
        function addGate() {
            const output = document.getElementById('gate-output').value.trim();
            const type = document.getElementById('gate-type').value;
            const inputs = document.getElementById('gate-inputs').value.trim();
            
            if (!output || !inputs) {
                alert('Por favor, completa todos los campos.');
                return;
            }
            
            const inputList = inputs.split(',').map(i => i.trim());
            gates.push({ output, type, inputs: inputList });
            
            updateGatesList();
            
            document.getElementById('gate-output').value = '';
            document.getElementById('gate-inputs').value = '';
        }
        
        function updateGatesList() {
            const gatesList = document.getElementById('gates-list');
            
            if (gates.length === 0) {
                gatesList.innerHTML = '<div class="gate-item">No hay compuertas definidas</div>';
                return;
            }
            
            gatesList.innerHTML = gates.map((gate, index) => `
                <div class="gate-item">
                    ${gate.output} = ${gate.type}(${gate.inputs.join(', ')})
                    <button class="btn btn-danger" style="float: right; padding: 4px 8px; font-size: 12px; margin: 0;" 
                            onclick="removeGate(${index})">❌</button>
                </div>
            `).join('');
        }
        
        function removeGate(index) {
            gates.splice(index, 1);
            updateGatesList();
        }
        
        function clearEquation() {
            document.getElementById('equation').value = '';
            document.getElementById('truth-table-container').innerHTML = '';
        }
        
        function clearCircuit() {
            gates = [];
            document.getElementById('gate-output').value = '';
            document.getElementById('gate-inputs').value = '';
            document.getElementById('final-output').value = 'F';
            updateGatesList();
            document.getElementById('truth-table-container').innerHTML = '';
        }
        
        function loadExample() {
            gates = [
                { output: 'nota', type: 'NOT', inputs: ['A'] },
                { output: 'notb', type: 'NOT', inputs: ['B'] },
                { output: 'and1', type: 'AND', inputs: ['nota', 'notb'] },
                { output: 'nand1', type: 'NAND', inputs: ['A', 'B'] },
                { output: 'xor1', type: 'XOR', inputs: ['C', 'D'] },
                { output: 'and2', type: 'AND', inputs: ['nand1', 'xor1'] },
                { output: 'F', type: 'OR', inputs: ['and1', 'and2'] }
            ];
            document.getElementById('final-output').value = 'F';
            updateGatesList();
        }
    </script>
</body>
</html>
'''

class CircuitAnalyzer:
    @staticmethod
    def evaluate_gate(gate_type, inputs):
        if gate_type == 'AND':
            return all(inputs)
        elif gate_type == 'OR':
            return any(inputs)
        elif gate_type == 'NOT':
            return not inputs[0]
        elif gate_type == 'NAND':
            return not all(inputs)
        elif gate_type == 'NOR':
            return not any(inputs)
        elif gate_type == 'XOR':
            return sum(inputs) % 2 == 1
        elif gate_type == 'XNOR':
            return sum(inputs) % 2 == 0
        else:
            return False
    
    @staticmethod
    def safe_eval(expression, variables, values):
        """Evalúa expresiones lógicas de forma segura"""
        try:
            # Crear diccionario de variables
            var_dict = dict(zip(variables, values))
            
            # Reemplazar operadores para Python
            expr = expression.replace('and', ' and ').replace('or', ' or ').replace('not', ' not ')
            expr = expr.replace('xor', '^')
            
            # Reemplazar XOR manualmente
            while '^' in expr:
                # Buscar patrón XOR simple
                import re
                xor_pattern = r'([A-Za-z_]\w*|\([^)]+\))\s*\^\s*([A-Za-z_]\w*|\([^)]+\))'
                match = re.search(xor_pattern, expr)
                if match:
                    left, right = match.groups()
                    xor_replacement = f'(({left}) != ({right}))'
                    expr = expr.replace(match.group(0), xor_replacement)
                else:
                    break
            
            # Evaluar la expresión
            result = eval(expr, {"__builtins__": {}}, var_dict)
            return bool(result)
        except:
            return False

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/analyze_equation', methods=['POST'])
def analyze_equation():
    try:
        data = request.get_json()
        variables_str = data['variables']
        equation = data['equation']
        
        variables = [v.strip() for v in variables_str.split(',')]
        num_vars = len(variables)
        
        table = []
        for i in range(2**num_vars):
            # Generar combinación de valores
            values = []
            for j in range(num_vars):
                values.append(bool(i & (1 << (num_vars - 1 - j))))
            
            # Evaluar ecuación
            output = CircuitAnalyzer.safe_eval(equation, variables, values)
            
            table.append({
                'inputs': [int(v) for v in values],
                'output': int(output)
            })
        
        return jsonify({
            'success': True,
            'table': table,
            'variables': variables
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/analyze_circuit', methods=['POST'])
def analyze_circuit():
    try:
        data = request.get_json()
        input_vars_str = data['input_vars']
        gates = data['gates']
        final_output = data['final_output']
        
        input_vars = [v.strip() for v in input_vars_str.split(',')]
        num_vars = len(input_vars)
        
        table = []
        gate_outputs = [gate['output'] for gate in gates]
        
        for i in range(2**num_vars):
            # Valores de entrada
            input_values = {}
            for j, var in enumerate(input_vars):
                input_values[var] = bool(i & (1 << (num_vars - 1 - j)))
            
            # Evaluar compuertas
            gate_values = {}
            gate_results = []
            
            for gate in gates:
                gate_inputs = [input_values.get(inp, gate_values.get(inp, False)) for inp in gate['inputs']]
                result = CircuitAnalyzer.evaluate_gate(gate['type'], gate_inputs)
                gate_values[gate['output']] = result
                gate_results.append(int(result))
            
            # Valor final
            final_value = gate_values.get(final_output, False)
            
            table.append({
                'inputs': [int(input_values[var]) for var in input_vars],
                'gates': gate_results,
                'final': int(final_value)
            })
        
        return jsonify({
            'success': True,
            'table': table,
            'input_vars': input_vars,
            'gate_outputs': gate_outputs,
            'final_output': final_output
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

if __name__ == '__main__':
    print("🚀 Iniciando Analizador de Circuitos Lógicos...")
    print("📱 Abre tu navegador en: http://localhost:5000")
    print("🔧 Para detener el servidor: Ctrl+C")
    app.run(debug=True, host='0.0.0.0', port=5000)