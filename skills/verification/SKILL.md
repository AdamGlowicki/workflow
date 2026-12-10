---
name: verification
description: Weryfikuj wymagania i wyniki pracy przed zgłoszeniem zakończenia lub przekazaniem zmian.
---

# Weryfikacja

1. Dla każdego istotnego kryterium akceptacji ustal, jakie sprawdzenie potwierdza rzeczywiste zachowanie.
2. Uruchom odpowiednie dostępne testy, walidatory lub kontrole manualne po ostatniej zmianie. Sprawdź wynik i kod wyjścia; nie opieraj się wyłącznie na wcześniejszych wynikach.
3. Sprawdź wpływ na istniejące zachowanie, przypadki brzegowe oraz zakres zmian. Jeśli istnieją ograniczenia środowiska, wskaż je zamiast pomijać.
4. Porównaj wynik z wymaganiami i planem. Jeśli istnieje `progress.md` zmiany, zapisz wyniki kontroli końcowych i aktualny stan, w tym wszelkie blokady.
5. Po potwierdzeniu wdrożenia zaktualizuj `architecture.md` feature'a tak, aby opisywał rzeczywisty stan, bez przedstawiania niewykonanych elementów jako gotowych. Wykonaj dwa przeglądy etapu, przedstaw podsumowanie i poczekaj na decyzję zgodnie z `AGENTS.md`. Etap `zakończono` i status `ukończone` ustaw dopiero po spełnieniu kryteriów zmiany i zatwierdzeniu zakończenia przez użytkownika. Jeśli pozostały blokady, nie oznaczaj jej jako ukończonej.

Nie twierdź, że testy, build lub wymaganie zostały spełnione, jeśli nie masz dowodu dla danego twierdzenia.
