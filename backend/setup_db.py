#!/usr/bin/env python
"""Script per configurare il database con dati di esempio"""

from app import app, db
from models import Company
from datetime import datetime, timedelta

def setup_database():
    """Configura il database e aggiunge dati di esempio"""
    
    with app.app_context():
        # Elimina tabelle esistenti (solo per setup)
        print('🧹 Pulizia database precedente...')
        db.drop_all()
        
        # Crea tutte le tabelle
        print('📊 Creazione tabelle...')
        db.create_all()
        
        # Dati di esempio
        companies_data = [
            {
                'name': 'Tech Innovations Srl',
                'legal_address': 'Via Roma 1',
                'legal_city': 'Milano',
                'operating_address': 'Via Milano 10',
                'operating_city': 'Milano',
                'revenue': 1500000,
                'employees_count': 45,
                'operating_sectors': 'Tecnologia, Software',
                'investment_sectors': 'AI, Cloud Computing',
                'notes': 'Primo contatto presso fiera tech 2026',
                'contact_date': datetime.utcnow() - timedelta(days=5)
            },
            {
                'name': 'ConsultingPro Italia',
                'legal_address': 'Via Torino 5',
                'legal_city': 'Torino',
                'operating_address': 'Via Piemonte 20',
                'operating_city': 'Torino',
                'revenue': 2000000,
                'employees_count': 65,
                'operating_sectors': 'Consulenza, Strategia',
                'investment_sectors': 'Trasformazione digitale',
                'notes': 'Contatto tramite LinkedIn',
                'contact_date': datetime.utcnow() - timedelta(days=10)
            },
            {
                'name': 'EcoSolutions Green',
                'legal_address': 'Via Verdi 8',
                'legal_city': 'Bologna',
                'operating_address': 'Via Ambiente 15',
                'operating_city': 'Bologna',
                'revenue': 800000,
                'employees_count': 25,
                'operating_sectors': 'Sostenibilità, Ambiente',
                'investment_sectors': 'Energie rinnovabili',
                'notes': 'Interessati a partnership',
                'contact_date': datetime.utcnow() - timedelta(days=3)
            }
        ]
        
        # Aggiungi aziende al database
        print('✅ Aggiunta aziende di esempio...')
        for company_data in companies_data:
            company = Company(**company_data)
            db.session.add(company)
        
        # Commit
        db.session.commit()
        
        print('\n✨ Database configurato con successo!')
        print(f'✅ Aggiunte {len(companies_data)} aziende di esempio!\n')

if __name__ == '__main__':
    setup_database()
