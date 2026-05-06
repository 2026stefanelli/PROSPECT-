from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import os
from config import config
from models import db, Company

# Inizializza Flask app
app = Flask(__name__)

# Configurazione
env = os.getenv('FLASK_ENV', 'development')
app.config.from_object(config[env])

# Inizializza database
db.init_app(app)

# Abilita CORS
CORS(app)

# ===== ROTTE API =====

@app.route('/', methods=['GET'])
def home():
    """Rotta homepage"""
    return jsonify({
        'message': '🚀 API PROSPECT - Gestione Clienti e Aziende',
        'version': '1.0.0',
        'endpoints': {
            'GET /api/companies': 'Ottieni tutte le aziende',
            'POST /api/companies': 'Aggiungi una nuova azienda',
            'GET /api/companies/<id>': 'Ottieni dettagli azienda',
            'PUT /api/companies/<id>': 'Aggiorna un\'azienda',
            'DELETE /api/companies/<id>': 'Elimina un\'azienda',
            'GET /api/stats': 'Statistiche generali'
        }
    }), 200

@app.route('/api/companies', methods=['GET'])
def get_companies():
    """Ottieni tutte le aziende"""
    try:
        # Parametri di paginazione
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        # Query con paginazione
        paginated = db.paginate(db.select(Company), page=page, per_page=per_page)
        
        companies = [company.to_dict() for company in paginated.items]
        
        return jsonify({
            'success': True,
            'data': companies,
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': paginated.total,
                'pages': paginated.pages
            }
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/companies', methods=['POST'])
def create_company():
    """Aggiungi una nuova azienda"""
    try:
        data = request.get_json()
        
        # Validazione
        if not data or 'name' not in data:
            return jsonify({'success': False, 'error': 'Nome azienda obbligatorio'}), 400
        
        # Controlla se esiste già
        existing = db.session.execute(
            db.select(Company).where(Company.name == data['name'])
        ).scalar_one_or_none()
        
        if existing:
            return jsonify({'success': False, 'error': 'Azienda già esiste'}), 409
        
        # Crea nuova azienda
        company = Company(
            name=data.get('name'),
            legal_address=data.get('legal_address'),
            legal_city=data.get('legal_city'),
            operating_address=data.get('operating_address'),
            operating_city=data.get('operating_city'),
            revenue=data.get('revenue'),
            employees_count=data.get('employees_count'),
            operating_sectors=data.get('operating_sectors'),
            investment_sectors=data.get('investment_sectors'),
            notes=data.get('notes'),
            contact_date=datetime.fromisoformat(data['contact_date']) if data.get('contact_date') else datetime.utcnow()
        )
        
        db.session.add(company)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Azienda creata con successo',
            'data': company.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/companies/<int:company_id>', methods=['GET'])
def get_company(company_id):
    """Ottieni dettagli di un'azienda"""
    try:
        company = db.session.get(Company, company_id)
        
        if not company:
            return jsonify({'success': False, 'error': 'Azienda non trovata'}), 404
        
        return jsonify({
            'success': True,
            'data': company.to_dict()
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/companies/<int:company_id>', methods=['PUT'])
def update_company(company_id):
    """Aggiorna un'azienda"""
    try:
        company = db.session.get(Company, company_id)
        
        if not company:
            return jsonify({'success': False, 'error': 'Azienda non trovata'}), 404
        
        data = request.get_json()
        
        # Aggiorna i campi forniti
        if 'name' in data:
            company.name = data['name']
        if 'legal_address' in data:
            company.legal_address = data['legal_address']
        if 'legal_city' in data:
            company.legal_city = data['legal_city']
        if 'operating_address' in data:
            company.operating_address = data['operating_address']
        if 'operating_city' in data:
            company.operating_city = data['operating_city']
        if 'revenue' in data:
            company.revenue = data['revenue']
        if 'employees_count' in data:
            company.employees_count = data['employees_count']
        if 'operating_sectors' in data:
            company.operating_sectors = data['operating_sectors']
        if 'investment_sectors' in data:
            company.investment_sectors = data['investment_sectors']
        if 'notes' in data:
            company.notes = data['notes']
        if 'contact_date' in data:
            company.contact_date = datetime.fromisoformat(data['contact_date'])
        
        company.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Azienda aggiornata con successo',
            'data': company.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/companies/<int:company_id>', methods=['DELETE'])
def delete_company(company_id):
    """Elimina un'azienda"""
    try:
        company = db.session.get(Company, company_id)
        
        if not company:
            return jsonify({'success': False, 'error': 'Azienda non trovata'}), 404
        
        db.session.delete(company)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Azienda eliminata con successo'
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Statistiche generali"""
    try:
        total_companies = db.session.query(Company).count()
        total_employees = db.session.query(db.func.sum(Company.employees_count)).scalar() or 0
        total_revenue = db.session.query(db.func.sum(Company.revenue)).scalar() or 0
        
        return jsonify({
            'success': True,
            'data': {
                'total_companies': total_companies,
                'total_employees': int(total_employees),
                'total_revenue': float(total_revenue)
            }
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    """Gestore errore 404"""
    return jsonify({'success': False, 'error': 'Endpoint non trovato'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Gestore errore 500"""
    db.session.rollback()
    return jsonify({'success': False, 'error': 'Errore interno del server'}), 500

# ===== MAIN =====

if __name__ == '__main__':
    with app.app_context():
        print('\n🚀 API PROSPECT in avvio...')
        print(f'📊 Database: {app.config["SQLALCHEMY_DATABASE_URI"]}')
        print('🌐 Accedi su http://127.0.0.1:5000\n')
        app.run(debug=True, port=5000)
