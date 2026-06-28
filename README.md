# Test-Driven Development Projekt (A1–A3)
Repository: **Repository:https://github.com/kabe7895/ESA_TST_E1**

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

# A2 – Shopping Cart (TDD mit Git History)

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

# A3 Mocking 

Der Test ersetzt `datetime.now()` durch einen festen Wert mittels `unittest.mock.patch`, um deterministische Testergebnisse zu gewährleisten. 

## Begründung der Mocking-Wahl

Die Methode `datetime.now()` wurde gemockt, weil sie von der aktuellen Systemzeit abhängt und somit bei jedem Testlauf unterschiedliche Ergebnisse liefern kann. Durch das Mocking wird ein fester Zeitwert verwendet, wodurch der Test reproduzierbar und unabhängig von äußeren Einflüssen wird.

---
# Einsatz von KI

Für die Umsetzung dieses Projekts wurde ChatGPT als unterstützendes Werkzeug eingesetzt. Die KI diente als Hilfe bei der Planung des Test-Driven-Development-Prozesses, der Erstellung von Unit-Tests, der Implementierung des Shopping Carts sowie beim Mocking einer externen Abhängigkeit. Alle Vorschläge wurden überprüft, angepasst und eigenständig in das Projekt integriert.

## Verwendeter Prompt

> „Hilf mir Schritt für Schritt ein TDD-Projekt in Python aufzubauen mit Unit Tests, Shopping Cart und Git-Commits im RED → GREEN → REFACTOR-Stil. Zusätzlich benötige ich ein Beispiel für Mocking einer externen Abhängigkeit.“

## Zusammenfassung der KI-Unterstützung

Die KI unterstützte bei:

- der Projektstruktur (Calculator, Shopping Cart und Mocking),
- der Erstellung von Unit-Tests einschließlich Exception-Tests,
- der Umsetzung des Shopping Carts nach dem TDD-Prinzip,
- der Implementierung eines Mocking-Beispiels mit `datetime.now()`,
- der Planung einer nachvollziehbaren Git-History im RED → GREEN → REFACTOR-Zyklus.

## Eigene Bewertung und Anpassungen

Die vorgeschlagenen Lösungen bildeten eine gute Grundlage, mussten jedoch an mehreren Stellen angepasst werden. Während der Umsetzung traten unter anderem folgende Probleme auf:

- Das `src`-Verzeichnis musste durch eine `__init__.py`-Datei als Python-Package eingerichtet werden.
- Importprobleme zwischen Quellcode und Tests mussten behoben werden.
- Fehler durch falsche Einrückungen (Indentation) in Testdateien wurden korrigiert.
- Die Tests mussten aus dem Projektverzeichnis (`root`) ausgeführt werden, damit alle Module gefunden wurden.
- Das Mocking-Beispiel wurde erweitert, sodass neben dem Rückgabewert auch das Verhalten der Methode überprüft wird.

## Fazit

Die KI wurde als Unterstützung für Struktur, Ideen und Codebeispiele genutzt. Die Integration in das Projekt, die Fehlerbehebung sowie die Anpassung an die Aufgabenstellung erfolgten eigenständig. Insbesondere die Projektstruktur, die Testausführung, das Mocking und die Git-History wurden manuell überprüft und entsprechend angepasst.

# Git History

Die Entwicklung wurde vollständig mit Git dokumentiert.

Anzeige der History:

```bash
git log --pretty=format:"%h | %cd | %s" --date=iso

PS C:\Users\kbkar\OneDrive\Dokumente\BHT\FS5\SWT\ESA_TST_E1> git log --oneline
22:29:31.002333 exec-cmd.c:266          trace: resolved executable dir: C:/Program Files/Git/mingw64/bin
22:29:31.010314 git.c:502               trace: built-in: git log --oneline
22:29:31.014312 run-command.c:674       trace: run_command: unset GIT_PAGER_IN_USE; LESS=FRX LV=-c less
22:29:31.014312 run-command.c:935       trace: start_command: less
0fa077b (HEAD -> main, origin/main) Add final project README
9b174fe A3: RED - add order service test with time dependency
97379b7 A2: GREEN - implement clear cart feature
dde67c2 A2: RED - add item updates total test
e66530b A2: GREEN - minimal cart implementation
8479db4 A2: RED - cart starts empty test
0d24903 A1: REFACTOR - improve code readability
f9fb8c9 A1: GREEN - implement calculator functions
5267e3e A1: RED - add calculator unit tests
5cfaed0 Initial project structure
PS C:\Users\kbkar\OneDrive\Dokumente\BHT\FS5\SWT\ESA_TST_E1> git log --pretty=format:"%h | %cd | %s" --date=iso
22:29:34.514213 exec-cmd.c:266          trace: resolved executable dir: C:/Program Files/Git/mingw64/bin
22:29:34.520335 git.c:502               trace: built-in: git log '--pretty=format:%h | %cd | %s' --date=iso
22:29:34.522345 run-command.c:674       trace: run_command: unset GIT_PAGER_IN_USE; LESS=FRX LV=-c less
22:29:34.522345 run-command.c:935       trace: start_command: less
0fa077b | 2026-06-28 11:16:22 +0200 | Add final project README
9b174fe | 2026-06-28 11:01:58 +0200 | A3: RED - add order service test with time dependency
97379b7 | 2026-06-28 10:49:39 +0200 | A2: GREEN - implement clear cart feature
dde67c2 | 2026-06-28 10:46:22 +0200 | A2: RED - add item updates total test
e66530b | 2026-06-28 10:44:41 +0200 | A2: GREEN - minimal cart implementation
8479db4 | 2026-06-28 10:43:55 +0200 | A2: RED - cart starts empty test
0d24903 | 2026-06-28 10:41:35 +0200 | A1: REFACTOR - improve code readability
f9fb8c9 | 2026-06-28 10:35:08 +0200 | A1: GREEN - implement calculator functions
5267e3e | 2026-06-28 10:28:28 +0200 | A1: RED - add calculator unit tests
5cfaed0 | 2026-06-28 10:25:34 +0200 | Initial project structure