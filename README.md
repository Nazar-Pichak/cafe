# Café „U Pole“ – Digitální objednávky

Tento projekt je jednoduchý systém pro správu objednávek v kavárně „U Pole“ s funkcemi pro **administrátora**, **zákazníky** i **zaměstnance**.
Byl vyvinut pro IT společnost v České Republice [SPECIAL1](https://www.special1.cz/) jako testovací úkol.


## 🔹 Funkce

### Pro administrátora
- Nejvyšší přístup a kompletní **CRUD** operace nad všemi entitami v databázi  
- Možnost vytvářet a měnit počet stolů v kavárně  
- Možnost vytvářet a měnit nápoje a jejich typy  
- Možnost vytvářet účty zaměstnancům a přiřazovat jim role  
- Možnost vytvářet a měnit objednávky  

### Pro zákazníky
- Výběr nápoje a jeho typu (např. Čaj → Zelený, Ovocný, Černý)  
- Volba stolu nebo naskenování QR kódu přímo na stole  
- Zobrazení seznamu objednávek pro daný stůl  

### Pro zaměstnance
- Dashboard dostupný pouze po přihlášení (`login_required`)  
- Zobrazení všech objednávek podle stolů s QR kódem stolu  
- Možnost:
  - Přijmout objednávku  
  - Odmítnout objednávku  
  - Dokončit objednávku  
- Automatické stavové přechody:
  - `Nová` → `Propáslá` po 10 minutách bez přijetí  
  - `Přijatá` → `Nestihnutá` po 15 minutách bez dokončení  
- Stav je synchronizován i pro zákazníka  

### Další
- Plně testované pomocí **Django unit testů**  
- Dockerizované prostředí (**Docker + docker-compose**)  
- QR kódy generované pomocí **`django-qr-code`**  


## Požadavky a spuštění projektu

### 🔹 Požadavky

- Docker & Docker Compose  
- Python 3.11 (uvnitř Docker image)  
- Django 4.2.x  
- `django-qr-code`  

### 🔹Spuštění

1. **Sestavení Docker image**:

```bash
docker-compose build
```
2. **Spuštění kontejneru**

```bash
docker-compose up
```

## Přihlašovácí udaje pro administratora a zamestnance

- Administrator
1. url: **http://localhost:8000/admin/** 
2. username: **admin**
3. password: **admin_password**


- Zamestnanec
1. url: **http://localhost:8000/staff/**
2. username: **Nazar**
3. password: **heslo_zamestnance**




