from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Company(db.Model):
    """Modello per le aziende"""
    __tablename__ = 'companies'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Informazioni base
    name = db.Column(db.String(255), nullable=False, unique=True, index=True)
    
    # Sedi
    legal_address = db.Column(db.String(255))
    legal_city = db.Column(db.String(100))
    operating_address = db.Column(db.String(255))
    operating_city = db.Column(db.String(100))
    
    # Dati finanziari
    revenue = db.Column(db.Float)  # Fatturato ultimo anno
    employees_count = db.Column(db.Integer)  # Numero dipendenti
    
    # Settori
    operating_sectors = db.Column(db.Text)  # Settori in cui operano
    investment_sectors = db.Column(db.Text)  # Settori di investimento
    
    # Metadati
    notes = db.Column(db.Text)  # Note aggiuntive
    contact_date = db.Column(db.DateTime, default=datetime.utcnow)  # Data contatto
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Converte il modello in dizionario"""
        return {
            'id': self.id,
            'name': self.name,
            'legal_address': self.legal_address,
            'legal_city': self.legal_city,
            'operating_address': self.operating_address,
            'operating_city': self.operating_city,
            'revenue': self.revenue,
            'employees_count': self.employees_count,
            'operating_sectors': self.operating_sectors,
            'investment_sectors': self.investment_sectors,
            'notes': self.notes,
            'contact_date': self.contact_date.isoformat() if self.contact_date else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }
    
    def __repr__(self):
        return f'<Company {self.name}>'
