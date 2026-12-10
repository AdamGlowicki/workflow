---
name: planning
description: Twórz wykonalny plan wieloetapowych zmian z zależnościami i kryteriami weryfikacji.
---

# Planowanie

1. Oprzyj plan na wymaganiach, projekcie zmiany, aktualnej architekturze feature'a i faktycznym stanie projektu. Wskaż ścieżki do dokumentów lub opisz projekt krótko przy drobnej zmianie.
2. Podziel pracę na atomowe zadania: każde ma jeden konkretny, możliwy do samodzielnego sprawdzenia rezultat. Nadaj zadaniom stabilne identyfikatory, np. `T1`, `T2`.
3. Dla każdego zadania podaj dokładne lub przewidywane pliki, zależności, konkretne kroki oraz test albo kontrolę potwierdzającą rezultat. Uwzględnij przygotowanie testu przed zmianą zachowania, gdy to możliwe, oraz przypadki brzegowe, regresje i dokumentację.
4. Ułóż zadania w kolejności wynikającej z zależności. Zaznacz ryzyka, nierozstrzygnięte decyzje i kroki wymagające zgody. Nie wymuszaj commitów ani nie zakładaj istnienia narzędzi bez sprawdzenia.
5. Dla złożonej lub wieloetapowej zmiany utwórz `plan.md` z szablonu w katalogu zmiany, zgodnie z `AGENTS.md`; przy drobnej zmianie zapisz krótki plan w `progress.md`. W istniejącym już `progress.md` umieść identyfikatory zadań, ich stan początkowy oraz ścieżkę do planu, jeśli jest osobno. Po planowaniu wykonaj bramkę po etapie: dwa przeglądy, podsumowanie i oczekiwanie na decyzję.

Przy prośbie o sam plan zakończ na planie. W przeciwnym razie przejdź do realizacji dopiero po zgodzie użytkownika i rozstrzygnięciu blokujących kwestii.
