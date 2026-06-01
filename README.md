# SAKHA_case.py

## English

This script is part of a scientific study on the comparative evaluation of transport systems under the conditions of the Republic of Sakha (Yakutia). It implements the **M_b efficiency index** — a composite indicator that accounts for productivity, revenue, investment, constraints, and risks of a transport system.

**Five transport modes are evaluated:** road (trucks), river, railway, aviation, and airships.

**How it works:**

The core formula is:

```
M_b = (Pr × Re) / (L × R × I)
```

where:
- `Pr` — throughput productivity (load capacity × speed × distance × 24h / working hours)
- `Re` — annual revenue after tax
- `I` — total investment (fleet + infrastructure × efficiency rate + operating costs)
- `L` — constraint factor (path × personnel × infrastructure, each scored 1–3)
- `R` — risk factor (sum of technical, natural, human, and economic risks + 1)

**Monte Carlo simulation** (100,000 iterations) is then run over all parameters using log-normal distributions for continuous variables and discrete perturbations for integer constraint scores. This yields a probability distribution of M_b for each transport mode, from which mean, median, percentiles, and pairwise dominance probabilities are computed.

**Best used for:** comparing transport alternatives for remote or hard-to-reach regions, feasibility studies, and scientific publications requiring stochastic robustness analysis.

**Requirements:** Python 3.8+, numpy, pandas, matplotlib, scipy.

---

## Русский

Скрипт является частью научного исследования по сравнительной оценке транспортных систем в условиях Республики Саха (Якутия). Реализован **интегральный показатель эффективности M_b** — комплексный индикатор, учитывающий производительность, выручку, инвестиции, ограничения и риски транспортной системы.

**Оцениваемые виды транспорта:** автомобильный, речной, железнодорожный, авиационный, дирижабли.

**Принцип работы:**

Основная формула:

```
M_b = (Pr × Re) / (L × R × I)
```

где:
- `Pr` — производительность (грузоподъёмность × скорость × расстояние × 24 / рабочие часы)
- `Re` — годовая выручка после налогообложения
- `I` — суммарные инвестиции (парк + инфраструктура × норматив эффективности + эксплуатационные расходы)
- `L` — фактор ограничений (путь × персонал × инфраструктура, каждый от 1 до 3)
- `R` — фактор рисков (сумма технических, природных, человеческих и экономических рисков + 1)

Затем запускается **симуляция Монте-Карло** (100 000 итераций): непрерывные параметры варьируются по логнормальному закону, целочисленные ограничения — дискретно. Результат — распределение вероятностей M_b для каждого вида транспорта с расчётом среднего, медианы, перцентилей и вероятностей попарного превосходства.

**Область применения:** сравнение транспортных альтернатив для труднодоступных регионов, технико-экономические обоснования, научные публикации с требованием стохастической надёжности выводов.

**Зависимости:** Python 3.8+, numpy, pandas, matplotlib, scipy.

---

## Монгол

Энэ скрипт нь Саха (Якут) Бүгд Найрамдах Улсын нөхцөлд тээврийн системийг харьцуулан үнэлэх шинжлэх ухааны судалгааны нэг хэсэг юм. **M_b үр ашгийн нэгдсэн үзүүлэлт**-ийг хэрэгжүүлсэн бөгөөд энэ нь бүтээмж, орлого, хөрөнгө оруулалт, хязгаарлалт, эрсдэлийг нэгтгэн тооцдог.

**Үнэлэгдэх тээврийн төрлүүд:** авто, голын, төмөр зам, нисэх онгоц, дирижабль.

**Ажиллах зарчим:**

Үндсэн томьёо:

```
M_b = (Pr × Re) / (L × R × I)
```

Энд:
- `Pr` — бүтээмж (ачааны даац × хурд × зай × 24 / ажлын цаг)
- `Re` — татварын дараах жилийн орлого
- `I` — нийт хөрөнгө оруулалт (парк + дэд бүтэц × норматив + үйлдлийн зардал)
- `L` — хязгаарлалтын хүчин зүйл (зам × ажилтан × дэд бүтэц, 1–3 оноо)
- `R` — эрсдэлийн хүчин зүйл (техникийн, байгалийн, хүний, эдийн засгийн эрсдэлийн нийлбэр + 1)

**Монте-Карло симуляци** (100,000 давталт) нь бүх параметрүүдийг логнормал тархалтаар хувьсгаж, тус бүр дэх M_b-ийн магадлалын тархалтыг тооцдог. Үр дүнд дундаж, медиан, перцентил болон хосолсон давуу байдлын магадлалыг гаргана.

**Хэрэглэх хамгийн тохиромжтой газар:** алслагдсан бүс нутгийн тээврийн хувилбаруудыг харьцуулах, техник-эдийн засгийн үндэслэл гаргах, стохастик найдвартай дүгнэлт шаарддаг шинжлэх ухааны нийтлэлд ашиглах.

**Шаардлага:** Python 3.8+, numpy, pandas, matplotlib, scipy.
