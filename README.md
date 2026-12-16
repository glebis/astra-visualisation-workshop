# Визуализация года с Astra

**Начните с результата без агента.** Скачайте ZIP и распакуйте. Откройте в браузере [year.html](skills/year-graphics/assets/year.html). На GitHub это исходный HTML, а не работающая страница: скачайте файл или архив. Интернет и подписка для упражнения не нужны.

1. Нажмите «Три сообщения». Получатся **три точки, два лепестка и один возврат через 9 минут**. [Пошаговое демо](skills/year-graphics/assets/day.html) показывает, из каких строк это берётся.
2. Выберите «Учебный год» и попробуйте пять готовых макетов: цветы, темы, партитура, пластинки, сравнение источников. Пять образцов SVG лежат рядом в `assets/`.
3. Нажмите «Изменить таблицу» и вставьте свои строки, либо загрузите CSV. Нажмите «Построить» → «Сохранить SVG» или «Сохранить PNG». [Пример CSV](skills/year-graphics/assets/starter.csv) работает сразу.

Для слабого агента поручите **только** подготовить строки по [схеме](skills/year-traces/SKILL.md) или, если он путает даты, заполните несколько строк вручную. Не просите генерировать график, CSS или код. Дизайн, легенда и экспорт уже реализованы в браузере. На одинаковой таблице будет одинаковое кодирование; подставив свои данные, вы получите тот же макет, а не обязательно те же числа. Для чата без файлов выберите в HTML «Примеры для чата» и используйте вымышленный пример. Личные данные не вставляйте в общий чат.

## Шесть самостоятельных шаблонов

Скачайте архив целиком через **Code → Download ZIP**. Каждый шаблон открывается отдельно, уже с выбранным графиком и своим примером. Агент нужен только чтобы подготовить данные или проговорить, что видно, а не чтобы писать код графика.

| Макет | Вопрос | Файлы |
|---|---|---|
| [Цветы](templates/flowers/) | Сколько разных дел я затрагивал за месяц? | [HTML](templates/flowers/template.html) · [CSV](templates/flowers/example.csv) · [запрос](templates/flowers/PROMPT.md) |
| [Темы](templates/topics/) | Что возвращалось из месяца в месяц? | [HTML](templates/topics/template.html) · [CSV](templates/topics/example.csv) · [запрос](templates/topics/PROMPT.md) |
| [Партитура](templates/score/) | Как я переходил от одной темы к другой? | [HTML](templates/score/template.html) · [CSV](templates/score/example.csv) · [запрос](templates/score/PROMPT.md) |
| [Пластинки](templates/records/) | В какое время начинались и сколько длились встречи? | [HTML](templates/records/template.html) · [CSV](templates/records/example.csv) · [запрос](templates/records/PROMPT.md) |
| [Два источника](templates/cross/) | Что есть только в календаре или только в заметках? | [HTML](templates/cross/template.html) · [CSV](templates/cross/example.csv) · [запрос](templates/cross/PROMPT.md) |
| [Выходные](templates/weekends/) | Как два типа событий распределяются по часам в субботу и воскресенье? | [HTML](templates/weekends/template.html) · [CSV](templates/weekends/example.csv) · [запрос](templates/weekends/PROMPT.md) |

Для работы только в чате откройте нужный «запрос» и скопируйте его с учебным CSV. Перед публикацией своей картинки прочтите контрольный результат; не отправляйте агенту личные тексты или имена.

## Скиллы в архиве

| Скилл | Когда открывать |
|---|---|
| [year-traces](skills/year-traces/SKILL.md) | Очистить выбранные записи и получить компактный обезличенный CSV. |
| [year-graphics](skills/year-graphics/SKILL.md) | Выбрать способ визуализации и не перепутать единицы. Внутри пять рабочих шаблонов; «Маршруты» здесь метод и упражнение, не шестая вкладка. |
| [year-experiment](skills/year-experiment/SKILL.md) | Превратить наблюдение в одно обратимое действие на неделю. |
| [data-visualisation](skills/data-visualisation/SKILL.md) | Проверить шкалы, кодирование, пропуски и достоверность вывода. |
| [editorial-design](skills/editorial-design/SKILL.md) | Собрать из данных печатную страницу, слайды или отчёт для чтения. |
| [art-direction](skills/art-direction/SKILL.md) | Найти визуальную идею и проверить первый взгляд, поля, иерархию и роль цвета. |
| [data-motion](skills/data-motion/SKILL.md) | Показать одну единицу, собрать её в целое и спланировать короткое видео. |
| [narrative-scrollytelling](skills/narrative-scrollytelling/SKILL.md) | Разложить историю на шаги и решить, когда открывать новый слой данных. |

Чтобы попробовать с агентом, откройте распакованную папку как рабочую директорию или приложите нужный `SKILL.md`. Файлы `references/`, `assets/` и `scripts/` сохраняйте рядом со скиллом. Начинайте с [нейтрального теста](TEST-PROMPT.md).

## Дополнительные скиллы

Уже есть в Humane: [layout-rules](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/layout-rules), [typography](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/typography), [ux-writing](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/ux-writing), [design-tokens](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/design-tokens), [brandkit](https://github.com/glebis/humane-agentic-design/tree/main/humane-craft/skills/brandkit), [jtbd](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/jtbd), [persona-review](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/persona-review) и [respondent-panel](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/respondent-panel). Для отчётов есть [tufte-report](https://github.com/glebis/claude-skills/tree/main/tufte-report). [wispr-analytics](https://github.com/glebis/claude-skills/tree/main/wispr-analytics) нужен только для собственных данных; не публикуйте сырой экспорт или фрагменты диктовки. `print-production` обсуждался как идея, не включён как готовый скилл.

## Проверка и публикация

`python3 smoke.py` проверяет комплект без сети (Python 3, без зависимостей). Сам воркшоп не требует Python. В репозитории только учебный комплект. Материалы для ведущего, записи, персональный атлас и реальные логи в комплект не входят. Не добавляйте уже опубликованные Humane-скиллы в другой маркетплейс без необходимости; каталог связывает их с оригиналами.
