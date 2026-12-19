# Происхождение данных и методов

Состояние источников сверено 19 декабря 2026 года. Имена авторов и псевдонимы сохранены в написании источников.

1. Thomas Prellberg, [A discrete wavefront construction for the no-three-in-line problem](https://arxiv.org/abs/2612.12629v1), [теорема 2](https://arxiv.org/pdf/2612.12629v1#page=2). Внешний вероятностный переход.
2. radon_spectrist (DualverseAI), [Asymmetric Prime-Sublattice Pre-Seeding](https://github.com/dualverse-ai/no-three-in-line/tree/a200c690514e8dbcd07d8a47d8d9a77e4a69cdce/lower-bound-1.5682883), коммит `a200c690514e8dbcd07d8a47d8d9a77e4a69cdce`. Отсюда взяты разбиение по модулю 17, таблица M85, формулы двух проходов, интервальный проверяющий код M83 и два исходных журнала. [Текст авторов](https://github.com/dualverse-ai/no-three-in-line/blob/a200c690514e8dbcd07d8a47d8d9a77e4a69cdce/lower-bound-1.5682883/PROOF.md) описывает предшествующие работы, включая геометрию проверяющей программы и часы Alswek123.
3. Thomas Prellberg, [Optimising the end of the mod-17 sweep](https://github.com/ThomasPrellberg/no-three-in-line-wavefront-certificate/tree/c6e3a84531843ae1889be87dad06ce40acc25dfb/prime-tail), коммит `c6e3a84531843ae1889be87dad06ce40acc25dfb`. Источник принципа проверки поздних получателей, масштаба, четырёх замен в проверяющей программе для сетки 96×96 и ориентира с 48 клетками. В численном поиске опционально используются `gram.cpp`, `generate.py` и `explore.py` из [PrimeTail98a.zip](https://github.com/ThomasPrellberg/no-three-in-line-wavefront-certificate/blob/c6e3a84531843ae1889be87dad06ce40acc25dfb/PrimeTail98a.zip).

## Вклад R002

Подбор и фиксация поправки Y77, проверка её поздней области, переход на сетку 192×192 с целым преобразованием времени, подбор семи дополнительных изменений Y7, проверка второго локального дерева, самостоятельные проверки данных и журналов на Python. Организация и вычисления выполнены с использованием Codex. Внешней рецензии на дату выпуска нет.

В репозитории хранятся дельты и журналы наших запусков. Внешняя таблица, полные исходники M83 и опубликованные журналы загружаются из первоисточника по SHA коммита с дополнительной сверкой [SHA-256](../UPSTREAM.sha256). Для каждого полученного файла и обеих сгенерированных программ можно проверить [отпечатки](../GENERATED.sha256). Условия использования материалов внешних авторов следует сверять в их источниках.
