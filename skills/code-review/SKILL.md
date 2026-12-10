---
name: code-review
description: Przeglądaj rezultaty etapów pod kątem błędów, zgodności z wymaganiami i braków w weryfikacji.
---

# Przegląd

1. Ustal zakres przeglądu i wymagane zachowanie; przeczytaj zmiany razem z niezbędnym kontekstem i testami.
2. Szukaj przede wszystkim rzeczywistych błędów, regresji, problemów bezpieczeństwa i przypadków nieobjętych testami. Nie przedstawiaj przypuszczeń jako faktów.
3. Dla każdego istotnego problemu podaj lokalizację, warunki wystąpienia, skutek i uzasadnienie. Uporządkuj wyniki według znaczenia.
4. Przy przeglądzie dokumentów sprawdź zgodność z wymaganiami, wykonalność, spójność i brakujące przypadki. Przy przeglądzie kodu sprawdź także zachowanie, regresje, bezpieczeństwo i testy. Nie zmieniaj rezultatu na podstawie ustaleń przeglądu bez decyzji użytkownika.
5. Gdy nie wykryto problemów, powiedz to wprost; wskaż istotne ograniczenia przeglądu.
6. Po każdym etapie wykonaj dwa osobne przeglądy zgodnie z bramką w `AGENTS.md`, zapisz każdy wynik i poczekaj na decyzję użytkownika. Przegląd całej zmiany jako osobny etap podlega tej samej bramce, bez tworzenia kolejnych etapów.
