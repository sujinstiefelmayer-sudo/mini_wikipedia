# Mini Wikipedia

## Projektbeschreibung

Mini Wikipedia ist eine Python-Anwendung zur Suche nach Wikipedia-Artikeln über eine textbasierte Benutzeroberfläche.

Benutzer können einen Suchbegriff eingeben und erhalten bei einem gefundenen Artikel den Titel, eine kurze Zusammenfassung und einen direkten Link zum Originalartikel.

Wird kein passender Artikel gefunden, bietet das Programm alternative Suchvorschläge an.

## Funktionen

- Textbasiertes Hauptmenü
- Suche nach Wikipedia-Artikeln
- Anzeige des Artikeltitels
- Ausgabe einer Zusammenfassung mit maximal 500 Zeichen
- Anzeige des direkten Wikipedia-Links
- Bis zu drei alternative Suchvorschläge
- Auswahl eines vorgeschlagenen Artikels
- Behandlung ungültiger Benutzereingaben

## Verwendete Technologien

- **Python:** Programmiersprache
- **Wikipedia-API (wikipediaapi):** Zugriff auf Wikipedia-Artikel
- **difflib:** Ermittlung ähnlicher Suchbegriffe

## Technische Umsetzung

Das Programm ist in mehrere Funktionen unterteilt:

- `show_menu()`: Zeigt das Hauptmenü an und verarbeitet die Menüauswahl.
- `search_article()`: Sucht einen Artikel und gibt dessen Informationen aus.
- `show_suggestions()`: Ermittelt alternative Suchvorschläge und ermöglicht deren Auswahl.
- `main()`: Steuert den Programmablauf.

## Projektziel

Das Projekt dient dazu, praktische Erfahrungen in der Python-Programmierung zu sammeln.

Im Mittelpunkt stehen die Anwendung von Funktionen, Schleifen, Bedingungen, Listen, Strings, Benutzereingaben und die Arbeit mit externen Bibliotheken.

## Projektstatus

Persönliches Lernprojekt in Entwicklung.

## Aktueller Entwicklungsstand

Die grundlegenden Such- und Anzeigefunktionen sind implementiert.

Die Suchfunktion unterstützt alternative Suchvorschläge und die Auswahl passender Artikel.

Das Projekt wird kontinuierlich weiterentwickelt. Weitere Verbesserungen an der Suchlogik und der Benutzerführung sind vorgesehen.
