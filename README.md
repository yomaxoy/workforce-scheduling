# Workforce Scheduling Application

Eine **Python-basierte Desktop-Anwendung** für constraint-basierte Mitarbeiter-Einsatzplanung mit OptaPy.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![OptaPy](https://img.shields.io/badge/OptaPy-8.31+-green.svg)](https://www.optapy.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📋 Features

### 🎯 Constraint-basierte Optimierung
- **Hard-Constraints**: Fähigkeitsabgleich, Arbeitszeitgesetze (ArbZG), keine Überlappungen
- **Soft-Constraints**: Präferierte Fähigkeiten, bevorzugte Arbeitszeiten, Workload-Verteilung
- **Feedback-System**: Iterative Verbesserung basierend auf Mitarbeiter-Feedback

### 👥 Mitarbeiter-Management
- Skills und Skill-Level-System
- Individuelle Zeitpräferenzen (bevorzugte Arbeitszeiten)
- Urlaubsverwaltung und Verfügbarkeitsstatus
- Präferierte Kolleg:innen für Teamarbeit

### 📅 Zeitplan-Verwaltung
- Interaktive Kalenderansicht (Tag/Woche/Monat)
- Drag & Drop für manuelle Anpassungen
- Automatische Constraint-Validierung
- Versionierung und Iterationen

### 📊 Analytics & Reporting
- Auslastungsstatistiken pro Mitarbeiter
- Constraint-Verletzungs-Analyse
- Performance-Metriken
- Feedback-Tracking

### 💾 Persistenz
- SQLite-Datenbank für lokale Speicherung
- Import/Export von Zeitplänen
- Automatische Backups

---

## 🚀 Installation

### Voraussetzungen
- **Python 3.8+**
- **Java Runtime Environment (JRE)** - für OptaPy/JPype

### Schritt 1: Repository klonen
```bash
git clone https://github.com/yomaxoy/workforce-scheduling.git
cd workforce-scheduling
```

### Schritt 2: Dependencies installieren
```bash
pip install -r requirements.txt
```

### Schritt 3: Anwendung starten
```bash
python main.py
```

---

## 📖 Verwendung

### Schnellstart: Testfall generieren

1. **Testfall erstellen**: Klicke auf "Testfall generieren" und wähle die Komplexität
2. **Zeitplan berechnen**: Klicke auf "Zeitplan berechnen"
3. **Ergebnis prüfen**: Kalenderansicht zeigt die optimierte Zuweisung

### Eigene Daten verwenden

1. **Mitarbeiter anlegen**:
   - Navigiere zu "Mitarbeiter" Tab
   - Klicke "Hinzufügen" und gib Name + Skills ein

2. **Aufgaben definieren**:
   - Navigiere zu "Aufgaben" Tab
   - Erstelle Aufgaben mit benötigten Skills und Dauer

3. **Skills verwalten**:
   - Button "Skills verwalten" öffnet den Skill-Editor
   - Füge neue Kategorien und Skills hinzu

4. **Zeitplan speichern/laden**:
   - "Zeitplan speichern" für Persistenz
   - "Zeitplan laden" für gespeicherte Pläne

### Feedback-basierte Optimierung

1. **Feedback sammeln**: Klicke "Feedback sammeln"
2. **Mitarbeiter auswählen**: Wähle Mitarbeiter für Feedback
3. **Bewertung abgeben**: "Finde ich gut" / "Lieber nicht" für Zuweisungen
4. **Neu optimieren**: "Mit Feedback optimieren" startet neue Iteration

---

## 🏗️ Architektur

```
workforce-scheduling/
├── core.py                 # Domänenmodell (Employee, Task, Schedule)
├── main.py                 # Einstiegspunkt
├── scheduling_app.py       # Haupt-Anwendungslogik
├── config/
│   └── constants.py        # Zentrale Konfiguration
├── services/
│   ├── schedule_service.py # Solver-Service
│   └── db_service.py       # Datenbank-Service
├── database/
│   ├── db_manager.py       # Datenbank-Manager
│   ├── db_employee.py      # Mitarbeiter-Persistenz
│   ├── db_task.py          # Aufgaben-Persistenz
│   └── ...
├── ui/
│   ├── main_view.py        # Haupt-UI
│   ├── calendar_view.py    # Kalenderansicht
│   └── detail_view.py      # Detail-Tabs
├── dialogs/
│   ├── employee_dialog2.py # Mitarbeiter-Editor
│   ├── task_dialog2.py     # Aufgaben-Editor
│   └── feedback_dialog.py  # Feedback-Dialog
├── tests/
│   ├── unit/               # Unit-Tests
│   ├── integration/        # Integration-Tests
│   └── conftest.py         # Pytest-Fixtures
└── requirements.txt        # Dependencies
```

### Tech-Stack
- **OptaPy**: Constraint-Programming (Solver)
- **Tkinter**: Desktop-UI-Framework
- **SQLite**: Lokale Datenbank
- **pytest**: Test-Framework

---

## 🔧 Konfiguration

### Solver-Timeouts anpassen

Bearbeite [config/constants.py](config/constants.py):

```python
SOLVER_TIME_LIMIT_SIMPLE = 10       # Sekunden
SOLVER_TIME_LIMIT_MEDIUM = 20
SOLVER_TIME_LIMIT_COMPLEX = 30
SOLVER_TIME_LIMIT_VERY_COMPLEX = 60
```

### Arbeitszeiten anpassen

```python
WORKING_HOURS_START = 8   # Arbeitsbeginn
WORKING_HOURS_END = 16    # Arbeitsende
```

### ArbZG-Limits

```python
MAX_DAILY_HOURS = 10           # Max. Stunden pro Tag
MIN_REST_HOURS = 11            # Mindest-Ruhezeit (§5 ArbZG)
MAX_CONSECUTIVE_DAYS = 5       # Max. konsekutive Arbeitstage
```

---

## 🧪 Tests ausführen

### Alle Tests
```bash
pytest
```

### Nur Unit-Tests
```bash
pytest tests/unit
```

### Mit Coverage
```bash
pytest --cov=. --cov-report=html
```

### Slow-Tests überspringen
```bash
pytest -m "not slow"
```

---

## 📊 Constraints-Referenz

### Hard-Constraints ❌ (müssen erfüllt sein)

| Constraint | Beschreibung |
|-----------|--------------|
| **Fehlende Fähigkeiten** | Mitarbeiter muss alle required_skills haben |
| **Aufgabenüberlappung** | Keine überlappenden Aufgaben pro Mitarbeiter |
| **Mitarbeiter nicht verfügbar** | Status muss AVAILABLE sein |
| **Außerhalb Arbeitszeit** | Aufgaben nur 8-16 Uhr |
| **Endet nach Arbeitsende** | Aufgaben dürfen nicht über 16 Uhr hinausgehen |

### Soft-Constraints ✅ (bevorzugt, aber optional)

| Constraint | Beschreibung |
|-----------|--------------|
| **Fähigkeitsübereinstimmung** | Bonus für mehr passende Skills |
| **Bevorzugte Fähigkeiten** | Mitarbeiter arbeitet gern mit diesen Skills |
| **Bevorzugte Arbeitszeiten** | In preferred_shift_type des Mitarbeiters |
| **Feedback-Berücksichtigung** | Aus vorherigen Iterationen |
| **Gleichmäßige Verteilung** | Minimiert Workload-Varianz |

---

## 📈 Roadmap

### ✅ Aktuell (v1.0 - POC)
- [x] Desktop-App mit Tkinter
- [x] OptaPy-Integration
- [x] SQLite-Persistenz
- [x] Feedback-System
- [x] Constraint-Analyzer

### 🚧 Nächste Schritte (v1.5)
- [ ] Vollständige Test-Coverage (Unit + Integration)
- [ ] Performance-Optimierung für große Datensätze
- [ ] Erweiterte Reporting-Features
- [ ] CSV-Import/Export

### 🔮 Zukunft (v2.0 - Production)
**Siehe [Migrationsplan](docs/Migrationsplan_Workforce_Scheduling.pdf)**
- [ ] Web-basierte Multi-User-Plattform
- [ ] FastAPI + React Frontend
- [ ] PostgreSQL + Multi-Tenancy
- [ ] LLM-gesteuerte Planungs-Eingabe (Claude API)
- [ ] Erweitetes Domänenmodell (Team-Tasks, Deadlines, Dependencies)
- [ ] Timefold-Solver (statt OptaPy)

---

## 🐛 Troubleshooting

### Java-Fehler beim Start
**Problem**: `JPype` kann JVM nicht finden

**Lösung**:
```bash
# Java installieren
# Windows: https://www.oracle.com/java/technologies/downloads/
# Linux: sudo apt-get install default-jre
# Mac: brew install openjdk

# JAVA_HOME setzen
export JAVA_HOME=/path/to/java
```

### Solver findet keine Lösung
**Problem**: Score bleibt bei "0hard/0soft"

**Mögliche Ursachen**:
1. **Zu restriktive Constraints**: Prüfe ob alle Mitarbeiter benötigte Skills haben
2. **Zu kurze Zeitlimits**: Erhöhe in [config/constants.py](config/constants.py)
3. **Zu wenige Zeitslots**: Generiere mehr Zeitslots

**Debug-Schritte**:
1. Aktiviere Constraint-Analyzer (Button in Toolbar)
2. Prüfe "Hard Constraint Verletzungen"
3. Passe Daten entsprechend an

### Performance-Probleme
**Problem**: Solver dauert sehr lange

**Lösungen**:
- Reduziere Anzahl der Aufgaben/Mitarbeiter
- Verwende niedrigere Komplexitätsstufe
- Erhöhe Zeitlimit für bessere Ergebnisse
- **Zukünftig (v2.0)**: Dedizierte Solver-Maschine mit mehr Ressourcen

---

## 🤝 Contributing

Beiträge sind willkommen! Bitte:

1. Fork das Repository
2. Erstelle einen Feature-Branch (`git checkout -b feature/amazing-feature`)
3. Commit deine Änderungen (`git commit -m 'Add amazing feature'`)
4. Push zum Branch (`git push origin feature/amazing-feature`)
5. Öffne einen Pull Request

### Code-Qualität
- Führe `pytest` aus (alle Tests müssen grün sein)
- Folge PEP 8 Konventionen
- Füge Docstrings hinzu
- Aktualisiere README bei neuen Features

---

## 📝 Lizenz

Dieses Projekt ist unter der MIT-Lizenz lizenziert.

---

## 👤 Autor

Entwickelt von **yomaxoy**

GitHub: [@yomaxoy](https://github.com/yomaxoy)

---

## 🙏 Danksagungen

- **OptaPy**: Constraint Programming Framework
- **Timefold/OptaPlanner**: Inspiration für Solver-Architektur
- **Claude (Anthropic)**: Development-Unterstützung

---

## 📞 Support

Bei Fragen oder Problemen:
- 🐛 [Issues](https://github.com/yomaxoy/workforce-scheduling/issues)
- 📧 E-Mail: [Ihre E-Mail]
- 💬 Discussions: [GitHub Discussions](https://github.com/yomaxoy/workforce-scheduling/discussions)

---

**Hinweis**: Dies ist ein Proof-of-Concept (POC). Für produktionsreife Features siehe [Migrationsplan v2.0](docs/Migrationsplan_Workforce_Scheduling.pdf).
