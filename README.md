# 🎯 PROSPECT - Gestione Clienti e Aziende

Programma per arricchire le informazioni delle aziende con cui entri in contatto.

## 📊 Informazioni Raccolte

- ✅ Nome azienda
- ✅ Sede legale (indirizzo e città)
- ✅ Sede operativa (indirizzo e città)
- ✅ Fatturato ultimo anno
- ✅ Numero dipendenti
- ✅ Settori operativi
- ✅ Settori di investimento
- ✅ Note aggiuntive
- ✅ Data di contatto

## 🚀 Quick Start

```bash
# 1. Clona il repository
git clone https://github.com/2026stefanelli/PROSPECT-.git
cd PROSPECT-

# 2. Crea ambiente virtuale
python3 -m venv venv
source venv/bin/activate

# 3. Installa dipendenze
pip install -r requirements.txt

# 4. Configura database
cd backend
python setup_db.py

# 5. Avvia l'API
python app.py
```

L'API sarà disponibile su `http://localhost:5000`

## 📚 Documentazione

Vedi [SETUP.md](SETUP.md) per istruzioni dettagliate di configurazione.

## 🛠️ Struttura del Progetto

```
PROSPECT-/
├── backend/
│   ├── app.py              # API Flask principale
│   ├── models.py           # Modello database
│   ├── config.py           # Configurazioni
│   └── setup_db.py         # Setup database
├── requirements.txt        # Dipendenze Python
├── .env.example            # Variabili ambiente
├── README.md               # Questo file
└── SETUP.md                # Guida setup
```

## 📖 API Endpoints

### GET /api/companies
Ottieni tutte le aziende

### POST /api/companies
Aggiungi una nuova azienda

### GET /api/companies/<id>
Ottieni dettagli di un'azienda

### PUT /api/companies/<id>
Aggiorna un'azienda

### DELETE /api/companies/<id>
Elimina un'azienda

## 👩‍💻 Autore

Silvia Stefanelli
