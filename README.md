# Test-Driven Development Projekt (A1–A3)

## Überblick

Dieses Projekt demonstriert die praktische Anwendung von:

- Unit Testing
- Test-Driven Development (TDD)
- Mocking externer Abhängigkeiten
- strukturierter Git-Entwicklung mit nachvollziehbarer History

Der Fokus liegt auf dem Entwicklungsprozess (RED → GREEN → REFACTOR) und nicht nur auf dem Endergebnis.

---

# A1 – Calculator (Unit Testing & TDD)

## Ziel

Implementierung eines einfachen Taschenrechners mit Unit Tests.

## Funktionen

- `add(a, b)` → Addition
- `divide(a, b)` → Division mit Exception bei Division durch 0

## TDD Ablauf

### 🔴 RED
Zuerst wurden Tests geschrieben, die zunächst fehlschlagen.

### 🟢 GREEN
Implementierung der minimalen Logik zur Erfüllung der Tests.

### 🔵 REFACTOR
Verbesserung der Codequalität ohne Änderung des Verhaltens.

---

# 🛒 A2 – Shopping Cart (TDD mit Git History)

## Ziel

Implementierung eines Warenkorbs mit vollständigem TDD-Zyklus.

## Funktionen

- Artikel hinzufügen
- Gesamtsumme berechnen
- Warenkorb leeren

## TDD Vorgehen

Jedes Feature wurde in drei Schritten entwickelt:

- 🔴 RED: Test schreiben
- 🟢 GREEN: Implementierung
- 🔵 REFACTOR: Code verbessern

## Beispiel Features

- Cart startet leer
- Item hinzufügen aktualisiert Summe
- Cart kann geleert werden

---

## 🔬 A3 Mocking Nachweis

Der Test ersetzt `datetime.now()` durch einen festen Wert mittels `unittest.mock.patch`, um deterministische Testergebnisse zu gewährleisten.

---

## Git History

Die Entwicklung wurde vollständig mit Git dokumentiert.

Anzeige der History:

```bash
git log --pretty=format:"%h | %cd | %s" --date=iso