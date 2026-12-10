---
name: implementation
description: Realizuj uzgodnione zmiany w istniejącym projekcie z dbałością o zgodność i testowalność.
---

# Realizacja

1. Przeczytaj aktualną architekturę feature'a, projekt, plan i postęp zmiany, jeśli istnieją, oraz kod i testy w obszarze zmiany. Wykorzystaj istniejące mechanizmy i zachowaj lokalne konwencje.
2. Wybierz następne zadanie z planu, którego zależności są spełnione, i oznacz je jako w toku w projektowym `progress.md`. Pracuj małymi krokami zgodnymi z zakresem. Dla zmian zachowania, gdy to możliwe, najpierw dodaj test pokazujący brakujące zachowanie lub błąd i sprawdź, że zawodzi z właściwego powodu.
3. Wprowadź rozwiązanie, obsługę istotnych błędów i przypadków brzegowych oraz bezpośrednio powiązaną dokumentację. Nie ukrywaj błędów pozornym sukcesem.
4. Uruchom odpowiednie testy dla zmienionego zachowania, a następnie szersze kontrole stosownie do ryzyka. Jeżeli testów nie da się uruchomić, zapisz przyczynę.
5. Po każdym zadaniu zapisz w `progress.md` jego identyfikator, stan oraz wykonaną kontrolę i wynik. Oznacz je jako ukończone dopiero po potwierdzeniu rezultatu; w razie blokady zapisz przyczynę i nie oznaczaj go jako ukończonego.
6. Jeśli realizacja wymaga zmiany projektu lub planu, najpierw sprawdź wpływ na wymagania i uzgodnij decyzje zmieniające zakres lub zachowanie. Zaktualizuj projekt zmiany, plan i postęp przed dalszą pracą. Po wznowieniu przeczytaj dokumenty i sprawdź faktyczny stan projektu, zamiast zakładać, że zapis postępu jest aktualny.
7. Po wykonaniu i sprawdzeniu wszystkich zadań wykonaj bramkę po etapie: dwa przeglądy, podsumowanie i oczekiwanie na decyzję. Do etapu `przegląd` przejdź dopiero po zgodzie użytkownika. Opis aktualnej architektury zaktualizuj po weryfikacji wdrożonych zmian, zgodnie z `AGENTS.md`.

Nie nadpisuj niepowiązanych zmian użytkownika. Jeśli konflikt uniemożliwia bezpieczną pracę, zatrzymaj się i wyjaśnij problem.
