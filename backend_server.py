#!/usr/bin/env python3
"""
Backend Server para Aplicação Financeira
Implementa todas as APIs necessárias para os testes do TestSprite
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import uuid
import datetime
from typing import Dict, List, Optional
import hashlib
import secrets
from functools import wraps

app = Flask(__name__)
CORS(app)  # Permite CORS para todas as rotas

# Armazenamento em memória (em produção seria um banco de dados)
users_db: Dict[str, Dict] = {}
transactions_db: Dict[str, Dict] = {}
accounts_db: Dict[str, Dict] = {}
categories_db: Dict[str, Dict] = {}

# Contadores para IDs
user_counter = 1
transaction_counter = 1
account_counter = 1
category_counter = 1

def generate_id(prefix: str, counter: int) -> str:
    """Gera um ID único com prefixo"""
    return f"{prefix}_{counter}"

def hash_password(password: str) -> str:
    """Hash simples da senha (em produção usar bcrypt)"""
    hashed = hashlib.sha256(password.encode()).hexdigest()
    print(f"🔍 DEBUG - hash_password('{password}') = {hashed}")
    return hashed

def verify_password(password: str, hashed: str) -> bool:
    """Verifica se a senha está correta"""
    computed_hash = hash_password(password)
    result = computed_hash == hashed
    print(f"🔍 DEBUG - verify_password: computed='{computed_hash}', stored='{hashed}', match={result}")
    return result

def generate_token() -> str:
    """Gera um token de autenticação"""
    return secrets.token_urlsafe(32)

def authenticate_user(token: str) -> Optional[str]:
    """Autentica usuário pelo token e retorna user_id"""
    for user_id, user_data in users_db.items():
        if user_data.get('token') == token:
            return user_id
    return None

def require_auth(f):
    """Decorador para endpoints que requerem autenticação"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Verificar header Authorization
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return jsonify({'error': 'Authorization header required'}), 401
        
        # Extrair token (formato: "Bearer <token>")
        try:
            token = auth_header.split(' ')[1] if auth_header.startswith('Bearer ') else auth_header
        except IndexError:
            return jsonify({'error': 'Invalid authorization format'}), 401
        
        # Verificar se token é válido
        user_id = authenticate_user(token)
        if not user_id:
            return jsonify({'error': 'Invalid or expired token'}), 401
        
        # Adicionar user_id ao request para uso na função
        request.current_user_id = user_id
        return f(*args, **kwargs)
    
    return decorated_function

# ==================== ENDPOINTS DE AUTENTICAÇÃO ====================

@app.route('/auth/signup', methods=['GET', 'POST'])
def signup():
    """Registra um novo usuário"""
    if request.method == 'GET':
        # Retornar informações sobre o endpoint
        return jsonify({
            'message': 'Signup endpoint - use POST method with email, password and displayName',
            'required_fields': ['email', 'password', 'displayName'],
            'example': {
                'email': 'user@example.com',
                'password': 'password123',
                'displayName': 'João Silva'
            }
        }), 200
    
    try:
        data = request.get_json()
        
        # Validação dos campos obrigatórios
        if not data or not all(key in data for key in ['email', 'password', 'displayName']):
            return jsonify({'error': 'Missing required fields: email, password, displayName'}), 400
        
        email = data['email'].lower().strip()
        password = data['password']
        display_name = data['displayName'].strip()
        
        # Validação básica
        if len(password) < 6:
            return jsonify({'error': 'Password must be at least 6 characters'}), 400
        
        if '@' not in email:
            return jsonify({'error': 'Invalid email format'}), 400
        
        # Verificar se email já existe
        for user_data in users_db.values():
            if user_data['email'] == email:
                return jsonify({'error': 'Email already registered'}), 409
        
        # Criar novo usuário
        global user_counter
        user_id = generate_id('user', user_counter)
        user_counter += 1
        
        users_db[user_id] = {
            'id': user_id,
            'email': email,
            'password': hash_password(password),
            'displayName': display_name,
            'createdAt': datetime.datetime.now().isoformat(),
            'token': generate_token()
        }
        
        return jsonify({
            'id': user_id,
            'email': email,
            'displayName': display_name,
            'token': users_db[user_id]['token']
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/auth/signin', methods=['GET', 'POST'])
def signin():
    """Faz login do usuário"""
    if request.method == 'GET':
        # Retornar informações sobre o endpoint
        return jsonify({
            'message': 'Login endpoint - use POST method with email and password',
            'required_fields': ['email', 'password'],
            'example': {
                'email': 'user@example.com',
                'password': 'password123'
            }
        }), 200
    
    try:
        data = request.get_json()
        print(f"🔍 DEBUG - Login attempt with data: {data}")

        if not data or not all(key in data for key in ['email', 'password']):
            print(f"❌ DEBUG - Missing required fields in data: {data}")
            return jsonify({'error': 'Missing required fields: email, password'}), 400

        email = data['email'].lower().strip()
        password = data['password']
        
        print(f"🔍 DEBUG - Processed email: '{email}', password length: {len(password)}")
        print(f"🔍 DEBUG - Current users in database: {list(users_db.keys())}")
        
        # Debug: mostrar todos os emails no banco
        for uid, user_data in users_db.items():
            print(f"🔍 DEBUG - User {uid}: email='{user_data['email']}'")

        # Validação básica
        if not email or not password:
            print(f"❌ DEBUG - Empty email or password")
            return jsonify({'error': 'Email and password are required'}), 400

        # Procurar usuário
        user_id = None
        user_data = None
        for uid, data in users_db.items():
            print(f"🔍 DEBUG - Comparing '{email}' with '{data['email']}'")
            if data['email'] == email:
                user_id = uid
                user_data = data
                print(f"✅ DEBUG - User found: {uid}")
                break

        # Se usuário não existe, retornar erro 401
        if not user_id:
            print(f"❌ DEBUG - User not found: {email}")
            print(f"🔍 DEBUG - Available users: {[u['email'] for u in users_db.values()]}")
            return jsonify({'error': 'Invalid credentials'}), 401

        # Debug da verificação de senha
        stored_hash = user_data['password']
        input_hash = hash_password(password)
        print(f"🔍 DEBUG - Stored hash: {stored_hash}")
        print(f"🔍 DEBUG - Input hash:  {input_hash}")
        print(f"🔍 DEBUG - Hashes match: {stored_hash == input_hash}")

        # Verificar senha
        if not verify_password(password, user_data['password']):
            print(f"❌ DEBUG - Invalid password for {email}")
            return jsonify({'error': 'Invalid credentials'}), 401

        # Gerar novo token
        new_token = generate_token()
        users_db[user_id]['token'] = new_token
        print(f"✅ DEBUG - Login successful for {email}, token: {new_token[:10]}...")

        return jsonify({
            'token': users_db[user_id]['token'],
            'user': {
                'id': user_id,
                'email': email,
                'displayName': users_db[user_id]['displayName']
            }
        }), 200

    except Exception as e:
        print(f"❌ DEBUG - Error in signin: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/auth/reset-password', methods=['GET', 'POST'])
def reset_password():
    """Solicita reset de senha"""
    if request.method == 'GET':
        # Retornar informações sobre o endpoint
        return jsonify({
            'message': 'Password reset endpoint - use POST method with email',
            'required_fields': ['email'],
            'example': {
                'email': 'user@example.com'
            }
        }), 200
    
    try:
        data = request.get_json()
        
        if not data or 'email' not in data:
            return jsonify({'error': 'Missing required field: email'}), 400
        
        email = data['email'].lower().strip()
        
        # Verificar se email existe
        user_exists = any(user_data['email'] == email for user_data in users_db.values())
        
        # Sempre retornar sucesso por segurança (não revelar se email existe)
        return jsonify({
            'message': 'If the email exists, a password reset link has been sent',
            'success': True
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ENDPOINTS DE CONTAS ====================

@app.route('/accounts', methods=['GET'])
@require_auth
def list_accounts():
    """Lista todas as contas do usuário"""
    try:
        # Filtrar contas do usuário autenticado
        user_accounts = [account for account in accounts_db.values() 
                        if account.get('user_id') == request.current_user_id]
        return jsonify(user_accounts), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/accounts', methods=['POST'])
@require_auth
def create_account():
    """Cria uma nova conta"""
    try:
        data = request.get_json()
        
        if not data or not all(key in data for key in ['name', 'type']):
            return jsonify({'error': 'Missing required fields: name, type'}), 400
        
        name = data['name'].strip()
        account_type = data['type']
        balance = data.get('balance', 0.0)
        limit = data.get('limit', 0.0)
        
        # Validação do tipo
        valid_types = ['checking', 'savings', 'credit_card', 'investment']
        if account_type not in valid_types:
            return jsonify({'error': f'Invalid account type. Must be one of: {valid_types}'}), 400
        
        # Criar nova conta
        global account_counter
        account_id = generate_id('account', account_counter)
        account_counter += 1
        
        accounts_db[account_id] = {
            'id': account_id,
            'name': name,
            'type': account_type,
            'balance': float(balance),
            'limit': float(limit),
            'user_id': request.current_user_id,
            'createdAt': datetime.datetime.now().isoformat()
        }
        
        return jsonify(accounts_db[account_id]), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/accounts/<account_id>', methods=['PUT'])
@require_auth
def update_account(account_id):
    """Atualiza uma conta existente"""
    try:
        if account_id not in accounts_db:
            return jsonify({'error': 'Account not found'}), 404
        
        # Verificar se a conta pertence ao usuário autenticado
        if accounts_db[account_id].get('user_id') != request.current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Atualizar campos fornecidos
        if 'name' in data:
            accounts_db[account_id]['name'] = data['name'].strip()
        if 'type' in data:
            if data['type'] not in ['checking', 'savings', 'credit_card', 'investment']:
                return jsonify({'error': 'Invalid account type'}), 400
            accounts_db[account_id]['type'] = data['type']
        if 'balance' in data:
            accounts_db[account_id]['balance'] = float(data['balance'])
        if 'limit' in data:
            accounts_db[account_id]['limit'] = float(data['limit'])
        
        accounts_db[account_id]['updatedAt'] = datetime.datetime.now().isoformat()
        
        return jsonify(accounts_db[account_id]), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/accounts/<account_id>', methods=['DELETE'])
@require_auth
def delete_account(account_id):
    """Exclui uma conta"""
    try:
        if account_id not in accounts_db:
            return jsonify({'error': 'Account not found'}), 404
        
        # Verificar se a conta pertence ao usuário autenticado
        if accounts_db[account_id].get('user_id') != request.current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        del accounts_db[account_id]
        return jsonify({'message': 'Account deleted successfully'}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ENDPOINTS DE TRANSAÇÕES ====================

@app.route('/transactions', methods=['GET'])
@require_auth
def list_transactions():
    """Lista transações do usuário com filtros opcionais"""
    try:
        limit = request.args.get('limit', type=int)
        transaction_type = request.args.get('type')
        
        # Filtrar transações do usuário autenticado
        user_transactions = [t for t in transactions_db.values() 
                           if t.get('user_id') == request.current_user_id]
        
        # Aplicar filtro por tipo
        if transaction_type:
            user_transactions = [t for t in user_transactions if t.get('type') == transaction_type]
        
        # Aplicar limite
        if limit:
            user_transactions = user_transactions[:limit]
        
        return jsonify(user_transactions), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/transactions', methods=['POST'])
@require_auth
def create_transaction():
    """Cria uma nova transação"""
    try:
        data = request.get_json()
        
        required_fields = ['amount', 'description', 'type', 'category', 'accountId', 'date']
        if not data or not all(key in data for key in required_fields):
            return jsonify({'error': f'Missing required fields: {required_fields}'}), 400
        
        # Verificar se conta existe e pertence ao usuário
        account_id = data['accountId']
        if account_id not in accounts_db:
            return jsonify({'error': 'Account not found'}), 404
        
        # Verificar se a conta pertence ao usuário autenticado
        if accounts_db[account_id].get('user_id') != request.current_user_id:
            return jsonify({'error': 'Access denied to account'}), 403
        
        # Validação do tipo
        if data['type'] not in ['income', 'expense']:
            return jsonify({'error': 'Type must be income or expense'}), 400
        
        # Criar nova transação
        global transaction_counter
        transaction_id = generate_id('transaction', transaction_counter)
        transaction_counter += 1
        
        transactions_db[transaction_id] = {
            'id': transaction_id,
            'amount': float(data['amount']),
            'description': data['description'].strip(),
            'type': data['type'],
            'category': data['category'].strip(),
            'accountId': account_id,
            'date': data['date'],
            'user_id': request.current_user_id,
            'createdAt': datetime.datetime.now().isoformat()
        }
        
        return jsonify(transactions_db[transaction_id]), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/transactions/<transaction_id>', methods=['PUT'])
@require_auth
def update_transaction(transaction_id):
    """Atualiza uma transação existente"""
    try:
        if transaction_id not in transactions_db:
            return jsonify({'error': 'Transaction not found'}), 404
        
        # Verificar se a transação pertence ao usuário autenticado
        if transactions_db[transaction_id].get('user_id') != request.current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Atualizar campos fornecidos
        if 'amount' in data:
            transactions_db[transaction_id]['amount'] = float(data['amount'])
        if 'description' in data:
            transactions_db[transaction_id]['description'] = data['description'].strip()
        if 'type' in data:
            if data['type'] not in ['income', 'expense']:
                return jsonify({'error': 'Type must be income or expense'}), 400
            transactions_db[transaction_id]['type'] = data['type']
        if 'category' in data:
            transactions_db[transaction_id]['category'] = data['category'].strip()
        if 'accountId' in data:
            if data['accountId'] not in accounts_db:
                return jsonify({'error': 'Account not found'}), 404
            transactions_db[transaction_id]['accountId'] = data['accountId']
        if 'date' in data:
            transactions_db[transaction_id]['date'] = data['date']
        
        transactions_db[transaction_id]['updatedAt'] = datetime.datetime.now().isoformat()
        
        return jsonify(transactions_db[transaction_id]), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/transactions/<transaction_id>', methods=['DELETE'])
@require_auth
def delete_transaction(transaction_id):
    """Exclui uma transação"""
    try:
        if transaction_id not in transactions_db:
            return jsonify({'error': 'Transaction not found'}), 404
        
        # Verificar se a transação pertence ao usuário autenticado
        if transactions_db[transaction_id].get('user_id') != request.current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        # Remover transação
        del transactions_db[transaction_id]
        
        # Retornar resposta simples para evitar problemas de conectividade
        response = jsonify({'message': 'Transaction deleted successfully'})
        response.status_code = 200
        
        # Adicionar headers para melhor compatibilidade
        response.headers['Content-Type'] = 'application/json'
        response.headers['Cache-Control'] = 'no-cache'
        
        return response
        
    except Exception as e:
        print(f"❌ Error deleting transaction {transaction_id}: {e}")
        return jsonify({'error': str(e)}), 500

# ==================== ENDPOINTS DE CATEGORIAS ====================

@app.route('/categories', methods=['GET'])
@require_auth
def list_categories():
    """Lista todas as categorias do usuário"""
    try:
        # Filtrar categorias do usuário autenticado
        user_categories = [cat for cat in categories_db.values() 
                          if cat.get('user_id') == request.current_user_id]
        return jsonify(user_categories), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/categories', methods=['POST'])
@require_auth
def create_category():
    """Cria uma nova categoria"""
    try:
        data = request.get_json()
        
        if not data or not all(key in data for key in ['name', 'type']):
            return jsonify({'error': 'Missing required fields: name, type'}), 400
        
        name = data['name'].strip()
        category_type = data['type']
        icon = data.get('icon', '📁')
        color = data.get('color', '#6b7280')
        
        # Validação do tipo
        if category_type not in ['income', 'expense']:
            return jsonify({'error': 'Type must be income or expense'}), 400
        
        # Criar nova categoria
        global category_counter
        category_id = generate_id('category', category_counter)
        category_counter += 1
        
        categories_db[category_id] = {
            'id': category_id,
            'name': name,
            'type': category_type,
            'icon': icon,
            'color': color,
            'user_id': request.current_user_id,
            'createdAt': datetime.datetime.now().isoformat()
        }
        
        return jsonify(categories_db[category_id]), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/categories/<category_id>', methods=['PUT'])
@require_auth
def update_category(category_id):
    """Atualiza uma categoria existente"""
    try:
        if category_id not in categories_db:
            return jsonify({'error': 'Category not found'}), 404
        
        # Verificar se a categoria pertence ao usuário autenticado
        if categories_db[category_id].get('user_id') != request.current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Atualizar campos fornecidos
        if 'name' in data:
            categories_db[category_id]['name'] = data['name'].strip()
        if 'type' in data:
            if data['type'] not in ['income', 'expense']:
                return jsonify({'error': 'Type must be income or expense'}), 400
            categories_db[category_id]['type'] = data['type']
        if 'icon' in data:
            categories_db[category_id]['icon'] = data['icon']
        if 'color' in data:
            categories_db[category_id]['color'] = data['color']
        
        categories_db[category_id]['updatedAt'] = datetime.datetime.now().isoformat()
        
        return jsonify(categories_db[category_id]), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/categories/<category_id>', methods=['DELETE'])
@require_auth
def delete_category(category_id):
    """Exclui uma categoria"""
    try:
        if category_id not in categories_db:
            return jsonify({'error': 'Category not found'}), 404
        
        # Verificar se a categoria pertence ao usuário autenticado
        if categories_db[category_id].get('user_id') != request.current_user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        del categories_db[category_id]
        return jsonify({'message': 'Category deleted successfully'}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ENDPOINTS AUXILIARES ====================

@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint de health check"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.datetime.now().isoformat(),
        'users_count': len(users_db),
        'accounts_count': len(accounts_db),
        'transactions_count': len(transactions_db),
        'categories_count': len(categories_db)
    }), 200

@app.route('/debug', methods=['GET'])
def debug_info():
    """Endpoint de debug para diagnóstico"""
    return jsonify({
        'users': list(users_db.keys()),
        'accounts': list(accounts_db.keys()),
        'transactions': list(transactions_db.keys()),
        'counters': {
            'user_counter': user_counter,
            'account_counter': account_counter,
            'transaction_counter': transaction_counter
        }
    }), 200

@app.route('/', methods=['GET'])
def root():
    """Endpoint raiz"""
    return jsonify({
        'message': 'Finance App Backend API',
        'version': '1.0.0',
        'endpoints': {
            'auth': ['/auth/signup', '/auth/signin', '/auth/reset-password'],
            'accounts': ['/accounts (GET, POST)', '/accounts/<id> (PUT, DELETE)'],
            'transactions': ['/transactions (GET, POST)', '/transactions/<id> (PUT, DELETE)'],
            'categories': ['/categories (GET, POST)', '/categories/<id> (PUT, DELETE)'],
            'health': ['/health']
        }
    }), 200

# ==================== INICIALIZAÇÃO DE DADOS DE TESTE ====================

def initialize_test_data():
    """Inicializa dados de teste para desenvolvimento"""
    global user_counter
    
    # Criar usuário de teste se não existir
    test_email = "franciscoprodutos92@gmail.com"
    test_password = "123456"
    
    # Verificar se usuário já existe
    user_exists = any(user_data['email'] == test_email for user_data in users_db.values())
    
    if not user_exists:
        user_id = generate_id("user", user_counter)
        user_counter += 1
        
        users_db[user_id] = {
            'email': test_email,
            'password': hash_password(test_password),
            'displayName': 'Francisco Test User',
            'token': None,
            'createdAt': datetime.datetime.now().isoformat(),
            'updatedAt': datetime.datetime.now().isoformat()
        }
        
        print(f"✅ Usuário de teste criado: {test_email}")
        print(f"   - ID: {user_id}")
        print(f"   - Password hash: {users_db[user_id]['password']}")
    else:
        print(f"✅ Usuário de teste já existe: {test_email}")

if __name__ == '__main__':
    import os
    
    print("🚀 Starting Finance App Backend Server...")
    
    # Inicializar dados de teste
    initialize_test_data()
    
    print("📋 Available endpoints:")
    print("   Authentication: /auth/signup, /auth/signin, /auth/reset-password")
    print("   Accounts: /accounts (GET, POST), /accounts/<id> (PUT, DELETE)")
    print("   Transactions: /transactions (GET, POST), /transactions/<id> (PUT, DELETE)")
    print("   Categories: /categories (GET, POST), /categories/<id> (PUT, DELETE)")
    print("   Health: /health")
    
    # Configuração para produção
    port = int(os.environ.get('PORT', 8000))
    debug = os.environ.get('FLASK_ENV') != 'production'
    
    print(f"🌐 Server running on port {port}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)
