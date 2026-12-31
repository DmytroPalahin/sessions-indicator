<div align="center">

# Custom Sessions Indicator

**Сессии, killzones, уровни ликвидности, цены открытия, opening range, initial balance и дашборд — один индикатор для TradingView, в котором настраивается всё.**

[![Pine Script](https://img.shields.io/badge/Pine%20Script-v6-2962FF)](https://www.tradingview.com/pine-script-docs/)
[![On TradingView](https://img.shields.io/badge/on-TradingView-131722?logo=tradingview&logoColor=white)](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/)
[![Version](https://img.shields.io/badge/version-4.8.2-blue)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-MPL--2.0-brightgreen)](LICENSE)
[![CI](https://github.com/DmytroPalahin/sessions-indicator/actions/workflows/ci.yml/badge.svg)](https://github.com/DmytroPalahin/sessions-indicator/actions/workflows/ci.yml)
[![Conventional Commits](https://img.shields.io/badge/Conventional%20Commits-1.0.0-FE5196?logo=conventionalcommits&logoColor=white)](https://www.conventionalcommits.org/)
[![Keep a Changelog](https://img.shields.io/badge/changelog-Keep%20a%20Changelog-E05735)](https://keepachangelog.com/en/1.1.0/)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)

[English](README.md) · **Русский** · [Français](README.fr.md)

[**Открыть на TradingView**](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/) · [Последний релиз](https://github.com/DmytroPalahin/sessions-indicator/releases/latest) · [Настройки](docs/SETTINGS.md) · [FAQ](docs/FAQ.md) · [История изменений](CHANGELOG.md) · [Сообщить об ошибке](https://github.com/DmytroPalahin/sessions-indicator/issues/new/choose)

<a href="https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/"><img src="docs/images/sessions-default.png" alt="Custom Sessions Indicator с настройками по умолчанию на EURUSD, 15 минут: боксы сессий Asia, Frankfurt, London и New York" width="100%"></a>

<sub>Настройки по умолчанию на EURUSD, 15 минут: Asia, Frankfurt, London и New York.</sub>

</div>

---

## Что это

Один индикатор на Pine Script v6, который размечает торговый день на графике. Сразу после установки он рисует сессии
Asia, Frankfurt, London и New York мягкими цветными боксами. Всё остальное включается одной галочкой и по умолчанию
выключено, поэтому график остаётся чистым, пока вы сами не попросите больше.

Его ищут под разными названиями: индикатор сессий для TradingView, максимумы и минимумы сессий, азиатский диапазон
(Asian range), киллзоны ICT (killzones), максимум и минимум предыдущего дня, пробой диапазона открытия (opening
range breakout), начальный баланс первого часа (initial balance). Здесь всё это в одном скрипте, а часы сессий сами
учитывают переход на летнее время.

> [!NOTE]
> **Часы не нужно ни пересчитывать, ни менять весной и осенью.** Каждая сессия живёт по часам своего города вместе с его
> летним временем: London круглый год начинается в 08:00 по Лондону, какой бы часовой пояс ни стоял на вашем графике.
> [Как это устроено, с картинкой перевода часов](docs/HOURS.md)

| № | Модуль | Что даёт |
| --- | -------- | ---------- |
| ① | **General** | Глубина истории, лимит таймфрейма и ваш часовой пояс, чтобы таблица показывала сессии по вашим часам |
| ② | **Sessions** | 5 слотов: Asia, Frankfurt, London, New York и один запасной, каждый по местному времени своего города. Название, часы, город и цвет меняются. Для индексов США есть готовый набор |
| ③ | **Session display** | Бокс, фон, оба варианта или скрыто · подпись с названием и диапазоном или название внутри бокса · линия открытия · середина 50% |
| ④ | **Session high / low levels** | High и low сессии остаются на графике, пока цена их не пробьёт |
| ⑤ | **Killzones** | Ещё 5 слотов со своим оформлением, с привычными окнами Asia / London / New York |
| ⑥ | **Previous day / week / month** | PDH/PDL, PWH/PWL, PMH/PML, их середины 50% и закрытие прошлого дня (PDC), на фьючерсах — расчётная цена биржи. Пробитые уровни могут остановиться или исчезнуть |
| ⑦ | **Opening prices** | Открытие дня, недели, месяца, полуночи и до трёх своих моментов дня, два из них со своим городом |
| ⑧ | **Opening range and initial balance** | Opening range и два initial balance — первый час Франкфурта и первый час Нью-Йорка, у каждого свой переключатель: бокс диапазона, продлённые линии с подписями, середина, проекции, размер диапазона относительно среднего, по желанию заливка между верхом и низом и метки пробоя; прошлые дни можно скрыть |
| ⑨ | **Time tools** | Разделители дней и подписи дней недели |
| ⑩ | **Dashboard** | Какая сессия открыта, её часы по вашему времени, сколько до конца или до открытия, диапазон против среднего, день против ADR |
| ⑪ | **Style** | Размер текста, стиль и толщина линий, подписи уровней, фильтр далёких уровней |
| ⑫ | **Alerts** | Начало сессий и киллзон, пробой уровней сессии и предыдущего дня, недели или месяца, пробой диапазонов — всё одним алертом TradingView |
| ⑬ | **Statistics** | Как часто high и low сессии потом пробивали и в какой сессии первой — подсчёт по барам вашего графика |

## Скриншоты

На каждой картинке тот же индикатор, в котором включено несколько галочек. В подписях указано, какие именно.

<table>
<tr>
<td width="50%" valign="top">
<a href="docs/images/sessions-background.png"><img src="docs/images/sessions-background.png" alt="Сессии в виде фоновых полос во всю высоту графика"></a>
<b>Сессии во всю высоту графика</b><br>
<sub>③ <i>Style</i> = <code>Background</code></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/sessions-labels-levels.png"><img src="docs/images/sessions-labels-levels.png" alt="Подписи сессий с диапазоном в пипсах и уровни high и low сессий, продлённые до пробоя"></a>
<b>Подписи и уровни сессий</b><br>
<sub>③ <i>Label</i> = <code>Name + range</code> · ④ <i>Extend session high / low until broken</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/killzones-levels.png"><img src="docs/images/killzones-levels.png" alt="Killzones в виде фоновых полос, high и low прошлого дня, открытие дня и открытие полуночи"></a>
<b>Killzones, прошлый день и цены открытия</b><br>
<sub>⑤ <i>Show killzones</i> · ⑥ <i>Previous day high / low</i> · ⑦ <i>Day open</i>, <i>Midnight open</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/opening-range.png"><img src="docs/images/opening-range.png" alt="Бокс opening range с продлёнными линиями, их подписями, серединой и двумя проекциями"></a>
<b>Opening range</b><br>
<sub>⑧ <i>Show opening range</i>, <i>Projection 2 ×</i> = <code>2</code></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/dashboard-time-tools.png"><img src="docs/images/dashboard-time-tools.png" alt="Дашборд со статусом, обратным отсчётом и диапазонами каждой сессии, разделители дней и подписи дней недели"></a>
<b>Дашборд и инструменты времени</b><br>
<sub>⑩ <i>Show dashboard</i> · ⑨ <i>Day separators</i>, <i>Weekday labels</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/publication-showcase.png"><img src="docs/images/publication-showcase.png" alt="Боксы сессий с подписями, killzones в виде боксов, high и low прошлого дня, открытие дня и дашборд на одном графике"></a>
<b>Несколько модулей вместе</b><br>
<sub>③ <i>Label</i> = <code>Name + range</code> · ⑤ <i>Show killzones</i>, <i>Style</i> = <code>Box</code> · ⑥ <i>Previous day high / low</i> · ⑦ <i>Day open</i> · ⑩ <i>Show dashboard</i>, <i>Hours on my clock</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/initial-balance.png"><img src="docs/images/initial-balance.png" alt="Два initial balance, первый час Франкфурта и первый час Нью-Йорка, у каждого подпись размера, продлённые линии и их подписи"></a>
<b>Initial balance</b><br>
<sub>⑧ <i>Show initial balance</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/ranges-together.png"><img src="docs/images/ranges-together.png" alt="Opening range и оба initial balance утром по Нью-Йорку, с общими подписями там, где их линии сходятся"></a>
<b>Opening range и initial balance вместе</b><br>
<sub>⑧ <i>Show opening range</i> · <i>Show initial balance</i>, утро по Нью-Йорку</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/dax-day.png"><img src="docs/images/dax-day.png" alt="Фьючерс DAX: аукцион открытия, час перед ним и дневной аукцион в виде закрашенных зон, цена в 17:30 и закрытие прошлого дня"></a>
<b>День на фьючерсе DAX</b><br>
<sub>⑧ <i>Opening range fill</i>, <i>IB fill</i> · ⑦ <i>Custom open 2</i> · ⑥ <i>Previous day close</i> · все настройки: <a href="docs/INITIAL-BALANCE.md#example-9--a-full-day-on-the-dax-future">пример 9</a></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/opening-prices.png"><img src="docs/images/opening-prices.png" alt="Цены открытия Лондона и Нью-Йорка, открытие дня и закрытие прошлого дня на одном графике"></a>
<b>Цены открытия по городам</b><br>
<sub>⑦ <i>Day open</i>, <i>Custom open 2</i>, <i>Custom open 3</i> · ⑥ <i>Previous day close</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/sessions-us-index.png"><img src="docs/images/sessions-us-index.png" alt="Nasdaq 100 с сессиями Asia, London, NY AM, Lunch и NY PM за два торговых дня"></a>
<b>Сессии для индексов США</b><br>
<sub>② <i>Session set</i> = <code>US index</code> · ③ <i>Label</i> = <code>Name</code>, <code>Center</code> · <a href="docs/SETTINGS.md#a-ready-set-for-us-indices">часы сессий</a></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/previous-day-close.png"><img src="docs/images/previous-day-close.png" alt="High, low и закрытие прошлого дня на фьючерсе DAX, с линиями предыдущих дней"></a>
<b>Прошлый день и его закрытие</b><br>
<sub>⑥ <i>Previous day high / low</i>, <i>Previous day close</i>, <i>Keep past periods</i> · ⑪ <i>Price in level labels</i></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/overnight-regular.png"><img src="docs/images/overnight-regular.png" alt="Ночь и основная сессия Nasdaq 100 двумя боксами, их low продлены вправо"></a>
<b>Ночь и основная сессия США</b><br>
<sub>② <code>1800-0930</code>, <code>0930-1600</code> · ④ <i>Extend session high / low until broken</i> · <a href="docs/SETTINGS.md#overnight-and-regular-hours">все настройки</a></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/vertical-lines.png"><img src="docs/images/vertical-lines.png" alt="Четыре цветные вертикальные линии в день на Nasdaq 100: открытие Лондона, 08:30, 09:30 и 16:00 по Нью-Йорку"></a>
<b>Вертикальные линии в выбранные часы</b><br>
<sub>⑤ <i>Show killzones</i>, строка длиной в одну минуту: <code>0930-0931</code> · <a href="docs/SETTINGS.md#vertical-lines-at-chosen-hours">все настройки</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/name-inside-the-box.png"><img src="docs/images/name-inside-the-box.png" alt="Названия Asia, London и New York крупно и бледно внутри своих боксов"></a>
<b>Название сессии внутри бокса</b><br>
<sub>③ <i>Name inside the box</i></sub>
</td>
<td width="50%" valign="top">
<a href="docs/images/previous-day-broken.png"><img src="docs/images/previous-day-broken.png" alt="High, low и середина прошлого дня на EURUSD, пробитые линии стали точечными и закончились на баре пробоя"></a>
<b>Какие уровни ещё не тронуты</b><br>
<sub>⑥ <i>Previous day high / low</i>, <i>Midline (50%)</i>, <i>Broken levels</i> = <code>Stop, faded</code> · <a href="docs/SETTINGS.md#levels-that-have-been-broken">как это работает</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/statistics.png"><img src="docs/images/statistics.png" alt="Таблица, которая считает, в какой сессии первой пробивали high и low Азии"></a>
<b>Статистика</b><br>
<sub>⑬ <i>Show statistics</i> · ⑩ <i>Show dashboard</i></sub>
</td>
<td width="50%" valign="top">
<b>Как читать</b><br>
На графике 214 дней. В 43% из них high Азии первым пробил Лондон, low — в 48%. В 35% дней high простоял до следующей азиатской сессии. Это подсчёт прошлого, а не прогноз: <a href="docs/SETTINGS.md#-statistics">как она считает</a>.
</td>
</tr>
</table>

<sub>EURUSD на 30, 15 и 5 минутах, фьючерс DAX и Nasdaq 100 на 15 минутах, светлая тема графика. Нажмите на картинку, чтобы открыть её в полном размере.</sub>

## Быстрый старт

**Из TradingView.** Откройте [публикацию на TradingView](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/) и нажмите **Use on chart**. Публикация
сделана с открытым кодом (open-source): TradingView показывает код на странице, и это файл из этого репозитория.

**Из исходника.**

1. Откройте [src/custom_sessions_indicator.pine](src/custom_sessions_indicator.pine) и скопируйте файл целиком.
2. В TradingView откройте любой график, затем **Pine Editor**.
3. Замените содержимое редактора скопированным кодом и нажмите **Add to chart**.
4. Откройте **Settings** индикатора и включите нужные модули. Подписи с названием и диапазоном сессии включаются в
   *③ Session display → Label*.

Для сессий нужен внутридневной график (по умолчанию 60 минут и ниже).

Индикатор работает на бесплатном плане TradingView, платный нужен только для алертов.
[Чем отличается бесплатный план](docs/FAQ.md#does-it-work-on-the-free-tradingview-plan)

## Сессии по умолчанию

Каждая сессия записана по местному времени своего города и сама следует переводу часов в нём. График рисует её по
вашим часам, пересчитывать ничего не нужно. Как это работает в те недели, когда часы перевели только в части городов,
показано в [HOURS.md](docs/HOURS.md).

| Слот | Название | Часы | Город | Включён |
| ------ | ---------- | ------ | ------- | --------- |
| 1 | Asia | 08:00 – 16:00 | Tokyo | да |
| 2 | Frankfurt | 08:00 – 09:00 | Frankfurt | да |
| 3 | London | 08:00 – 16:00 | London | да |
| 4 | New York | 08:00 – 16:00 | New York | да |
| 5 | Sydney | 08:00 – 16:00 | Sydney | нет |

Asia, London, New York и Sydney — это рабочий день своего города с 08:00 до 16:00. Frankfurt — час перед открытием
Лондона. Asia синяя, Frankfurt фиолетовая, London зелёная, New York
оранжевая; боксы мягкие, без рамки. Настройка *③ Session display → Style → Background* закрашивает всю высоту
графика вместо диапазона.

Для Nasdaq, S&P 500 и Dow есть готовый набор: *② Session set → US index* рисует вместо строк Asia, London, NY AM, Lunch
и NY PM. Часы и картинка — [в описании настроек](docs/SETTINGS.md#a-ready-set-for-us-indices).

Killzones по умолчанию: Asia 20:00 – 00:00, London 02:00 – 05:00, NY AM 07:00 – 10:00, NY Lunch 12:00 – 13:00,
NY PM 13:30 – 16:00, по нью-йоркскому времени — это *Clock* той же группы. Это общепринятые значения, а не правило:
любое окно можно изменить.

Включите *⑩ Dashboard → Hours on my clock*, и небольшая таблица покажет часы каждой сессии по вашим часам.
TradingView не сообщает индикатору, какой часовой пояс показывает ваш график, поэтому выберите его в
*① General → My timezone*. Чтобы вводить часы так, как вы видите их на графике, снимите галочку *Hours are local*
под строками сессий.

## Документация

Подробная документация написана на английском.

| Документ | Зачем читать |
| ---------- | -------------- |
| [docs/SETTINGS.md](docs/SETTINGS.md) | что делает каждая настройка и какое у неё значение по умолчанию |
| [docs/HOURS.md](docs/HOURS.md) | почему сессии остаются на месте при переводе часов и по каким часам живёт каждый модуль |
| [docs/INITIAL-BALANCE.md](docs/INITIAL-BALANCE.md) | настроить initial balance под свой рынок и понять, что он рисует, — на примерах |
| [docs/TIMEFRAMES.md](docs/TIMEFRAMES.md) | что показывает каждый таймфрейм графика, от 1 минуты до 4 часов, со снимками |
| [docs/FAQ.md](docs/FAQ.md) | что делать, если ничего не рисуется или сессии сдвинуты на час |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | понять или изменить код |
| [docs/TESTING.md](docs/TESTING.md) | проверить изменение перед отправкой |
| [CONTRIBUTING.md](CONTRIBUTING.md) | настроить инструменты, отправить изменение, узнать, как устроены проверки и релизы репозитория |
| [docs/PUBLISHING.md](docs/PUBLISHING.md) | как опубликовать релиз на TradingView |
| [CHANGELOG.md](CHANGELOG.md) | что менялось между версиями |
| [SUPPORT.md](SUPPORT.md) | где задать вопрос или сообщить о проблеме |

## Как он себя ведёт

- **Не заглядывает в будущее.** Значения прошлого дня, недели и месяца берутся со сдвигом на один бар, поэтому
  исторический бар показывает ровно то, что было известно на момент его закрытия.
- **Уровень сессии пробивается, когда цена проходит через него.** High пробит более высоким high, low — более
  низким low.
- **Пробой opening range и initial balance требует закрытия.** Если метки включены, метка появляется, когда бар
  закрылся за пределами диапазона.
- **Актуальные уровни не пропадают.** TradingView хранит только 500 самых новых линий, подписей и боксов. Текущие
  уровни перерисовываются на последнем баре, поэтому лимит убирает только старую историю.

## Ограничения

Они следуют из того, как работают Pine Script и TradingView. Они перечислены, чтобы ничто не стало сюрпризом.

- Сессии, killzones, opening range и initial balance — внутридневные инструменты. Выше таймфрейма из *① General*,
  по умолчанию это 1 час, они скрываются: бары старших таймфреймов начинаются не там, где начинаются сессии.
  Если больше ничего не включено, график там пуст.
  До этого лимита уровни диапазонов точны на любом таймфрейме, а бокс накрывает бары, в которые попадает окно:
  у 09:30 – 10:30 на 1 часе бокс идёт с 09:00 до 11:00. Все таймфреймы показаны в
  [docs/TIMEFRAMES.md](docs/TIMEFRAMES.md).
- Уровни далеко от цены сжимают свечи, потому что TradingView вписывает в шкалу цены все уровни индикатора.
  Их убирает настройка *⑪ Style → Hide levels farther than* или пункт *Scale price chart only* в меню шкалы цены.
- Часы дашборда идут по расписанию, а не по календарю биржи: о выходных и праздниках они не знают. Как любой скрипт,
  дашборд обновляется, когда на график приходит тик.
- Средние значения сессий считаются по барам, загруженным на график.

## Статус проекта

Версия 4.8.2 — текущий релиз, и именно она опубликована на TradingView. Она компилируется и работает без ошибок и
предупреждений и запускалась на графиках форекса, крипты, фьючерсов и акций, на форексе — на всех таймфреймах от 1
секунды до недели. Что проверено и что ещё осталось, записано в журнале проверок в [docs/TESTING.md](docs/TESTING.md).

## Планы

- Проекции стандартных отклонений от диапазона выбранной сессии
- Профиль объёма сессии
- Когда список уровней заполнен, сначала убирать пробитые уровни, а не действующие
- Сессионный VWAP с пересчётом от начала сессии, дня, недели или месяца — модуль написан и проверен на живых
  графиках, был в версиях 1.0–1.4: его код хранит тег [`v1.4.0`](https://github.com/DmytroPalahin/sessions-indicator/tree/v1.4.0) до одного из следующих
  релизов

Есть идея? [Откройте запрос на новую функцию](https://github.com/DmytroPalahin/sessions-indicator/issues/new/choose).

## Ссылки

| | |
| --- | --- |
| Индикатор на TradingView | [Sessions, Killzones, Opening Range and Dashboard with Auto DST](https://www.tradingview.com/script/aK5XyDPb-Sessions-Killzones-Opening-Range-and-Dashboard-with-Auto-DST/) |
| Автор на TradingView | [dmitry_plhn](https://www.tradingview.com/u/dmitry_plhn/) |
| Обучающая идея на TradingView | [How to read a trading day by sessions: Asia, London, New York](https://www.tradingview.com/chart/EURUSD/FphEacgY-How-to-read-a-trading-day-by-sessions-Asia-London-New-York/) (на английском) |
| Обучающая идея на TradingView | [Killzones and opening prices: one clean intraday chart](https://www.tradingview.com/chart/NAS100USD/hAzMYkwU-Killzones-and-opening-prices-one-clean-intraday-chart/) (на английском) |
| Исходный код | [src/custom_sessions_indicator.pine](src/custom_sessions_indicator.pine) |
| Последний релиз | [DmytroPalahin/sessions-indicator/releases/latest](https://github.com/DmytroPalahin/sessions-indicator/releases/latest) |
| Все релизы | [Releases](https://github.com/DmytroPalahin/sessions-indicator/releases) · [История изменений](CHANGELOG.md) |
| Ошибки и идеи | [Issues](https://github.com/DmytroPalahin/sessions-indicator/issues) |
| Сообщения о безопасности | [SECURITY.md](SECURITY.md) |

## Участие и поддержка

Сообщения об ошибках, идеи и pull request приветствуются. Начните с [CONTRIBUTING.md](CONTRIBUTING.md): каждое
изменение, включая мои, проходит через issue и pull request, а `make` запускает те же проверки, что и CI, кроме
pre-commit-хуков. Где получить помощь, написано в [SUPPORT.md](SUPPORT.md). Пожалуйста, соблюдайте
[Code of Conduct](CODE_OF_CONDUCT.md).

## Лицензия

[Mozilla Public License 2.0](LICENSE). Скрипт можно использовать, менять и распространять; изменения его файлов
остаются открытыми под той же лицензией.

## Отказ от ответственности

Индикатор — это инструмент разметки графика. Он не является финансовой рекомендацией и не предсказывает рынок.
Торговля связана с риском, и решения вы принимаете сами.
