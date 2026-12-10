---
name: architecture
description: Projektuj rozwiązania techniczne dla zmian wymagających istotnych decyzji architektonicznych.
---

# Projekt rozwiązania

1. Poznaj istniejącą architekturę, interfejsy, zależności i konwencje związane z zadaniem.
2. Wybierz najprostszy wariant spełniający wymagania; przy istotnych alternatywach opisz kompromisy i uzasadnij wybór.
3. Określ granice komponentów, przepływ danych, kontrakty, przypadki błędów, zgodność wsteczną, bezpieczeństwo i wpływ na wdrożenie, jeśli dotyczą zmiany.
4. Wskaż ryzyka i sposób ich sprawdzenia. Rozstrzygnięcia zmieniające wymagania lub zachowanie uzgodnij z użytkownikiem.
5. Najpierw utwórz rejestr postępu z etapem `architektura`. Dla złożonej lub wieloetapowej zmiany zapisz projekt w `design.md` według szablonu `templates/architecture.md` i zasad z `AGENTS.md`; przy drobnej zmianie zapisz krótki projekt w `progress.md`. Przeczytaj aktualną architekturę feature'a, jeśli istnieje. Zapisz cel, kryteria akceptacji, ważne założenia i różnice względem obecnego stanu.
6. Po opracowaniu projektu wykonaj bramkę po etapie opisaną w `AGENTS.md`: dwa przeglądy, podsumowanie i oczekiwanie na decyzję. Nie przechodź do planowania bez zgody. Nie aktualizuj opisu wdrożonej architektury proponowanymi zmianami przed ich realizacją i weryfikacją.

Przy istotnej decyzji wpływającej na zakres lub zachowanie uzgodnij ją z użytkownikiem przed planowaniem; jeśli użytkownik wymaga zatwierdzenia projektu, poczekaj na nie. Wynik ma być wystarczająco konkretny, by zaplanować realizację bez narzucania niepotrzebnej złożoności.
