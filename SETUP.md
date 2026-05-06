# 📖 Guida Setup - PROSPECT

## Prerequisiti

- Python 3.8+
- pip (package manager)
- Git

## 🔧 Installazione Passo per Passo

### Step 1: Clona il Repository

```bash
git clone https://github.com/2026stefanelli/PROSPECT-.git
cd PROSPECT-
```

### Step 2: Crea l'Ambiente Virtuale

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

Dovrai vedere `(venv)` all'inizio della riga del terminale.

### Step 3: Installa le Dipendenze

```bash
pip install -r requirements.txt
```

### Step 4: Configura il Database

```bash
cd backend
python setup_db.py
```

Dovresti vedere:
```
✨ Database configurato con successo!
✅ Aggiunte 3 aziende di esempio!
```

### Step 5: Avvia l'API

```bash
python app.py
```

Dovresti vedere:
```
🚀 API PROSPECT in avvio...
📊 Database: sqlite:///companies.db
🌐 Accedi su http://127.0.0.1:5000
 * Running on http://127.0.0.1:5000
```

## 🧪 Test dell'API

Apri un **nuovo terminale** (mantieni app.py in esecuzione) ed esegui:

### Visualizza tutte le aziende
```bash
curl http://localhost:5000/api/companies
```

### Aggiungi una nuova azienda
```bash
curl -X POST http://localhost:5000/api/companies \
  -H "Content-Type: application/json" \
  -d '{
    "name": "MiaAzienda Srl",
    "legal_address": "Via Roma 1",
    "legal_city": "Milano",
    "operating_address": "Via Milano 10",
    "operating_city": "Roma",
    "revenue": 500000,
    "employees_count": 50,
    "operating_sectors": "Tecnologia, Consulenza",
    "investment_sectors": "Cloud Computing",
    "notes": "Primo contatto 2026"
  }'
```

## 🚨 Troubleshooting

### Errore: "requirements.txt not found"
**Soluzione:** Assicurati di essere nella cartella `PROSPECT-` principale
```bash
cd ~/PROSPECT-
```

### Errore: "can't open file 'setup_db.py'"
**Soluzione:** Devi essere nella cartella `backend`
```bash
cd backend
```

### Errore: "command not found: python3"
**Soluzione (macOS):** Installa Python da https://www.python.org

### Porta 5000 già in uso
**Soluzione:** Modifica la porta in `app.py` (riga 113):
```python
app.run(debug=True, port=5001)  # Usa 5001 invece di 5000
```

## 📁 File Generati

Dopo aver eseguito `setup_db.py`, vedrai:
- `backend/companies.db` - Database SQLite con i dati

## 🔐 Variabili di Ambiente

Copia `.env.example` in `.env` per configurare:
```bash
cp .env.example .env
```

Modifica i valori secondo le tue esigenze.

## ✅ Checklist Setup

- [ ] Repository clonato
- [ ] Ambiente virtuale creato e attivato
- [ ] Dipendenze installate
- [ ] Database configurato
- [ ] API in esecuzione su http://localhost:5000
- [ ] API testata con curl

Bravo! 🎉 Sei pronto a usare PROSPECT!
