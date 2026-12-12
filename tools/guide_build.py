# -*- coding: utf-8 -*-
from pathlib import Path
from html import escape as e

GUIDE=[tuple(line.split('|')) for line in Path(__file__).with_name('field_guide.txt').read_text(encoding='utf8').splitlines() if line.strip() and not line.startswith('#')]

QUIZ_QUESTIONS = [
    ('Световой год измеряет…','Расстояние','Время','Скорость','light-year','cosmos'),
    ('Какая точка орбиты ближе всего к Солнцу?','Перигелий','Афелий','Барицентр','perihelion','worlds'),
    ('Что показывает спектр?','Распределение сигнала по длинам волн','Только размеры объекта','Только возраст объекта','spectrum','cosmos'),
    ('Почему Луна обращена одной стороной к Земле?','Приливный захват','Она не вращается','Земля закрывает вторую сторону','tidal-lock','worlds'),
    ('Что измеряет фотометрия?','Яркость','Массу','Расстояние напрямую','photometry','cosmos'),
    ('Чем отличается парсек от светового года?','Это другая единица длины','Это единица времени','Это единица массы','parsec','cosmos'),
    ('Что такое барицентр?','Общий центр масс','Край атмосферы','Самая дальняя точка орбиты','barycenter','worlds'),
    ('Что происходит при транзите планеты?','Она проходит по видимому диску звезды','Она обязательно улетает из системы','Она перестаёт вращаться','transit','cosmos'),
    ('Что означает эксцентриситет ноль?','Круговая орбита','Параболическая орбита','Отсутствие гравитации','eccentricity','worlds'),
    ('Что передаёт телеметрия?','Измерения с борта','Звук через вакуум','Только фотографии','telemetry','missions'),
    ('Какой аппарат совершил посадку на спутник Сатурна Титан в 2005 году?','Зонд «Гюйгенс»','Аппарат «Новые горизонты»','Зонд «Вояджер-2»','gravity-assist','missions'),
    ('Зачем солнечному зонду «Паркер» семь пролётов мимо Венеры?','Чтобы погасить орбитальную скорость и приблизиться к Солнцу','Чтобы дозаправиться в её атмосфере','Чтобы сфотографировать Марс с другой стороны','alfven-surface','missions'),
    ('Что такое марсианский сол?','Солнечные сутки на Марсе (24 ч 39 мин)','Единица расстояния до Марса','Название пылевой бури','sol','worlds'),
    ('Какой спутник Юпитера скрывает глобальный солёный океан под ледяной корой?','Европа','Ио','Фобос','tidal-heat','worlds'),
    ('Как назывался первый вертолёт, совершивший управляемый полёт на другой планете?','«Индженьюити»','«Оппортьюнити»','«Галилео»','sky-crane','missions'),
    ('Почему телескоп «Джеймс Уэбб» работает вблизи точки Лагранжа L2?','Там Солнце, Земля и Луна находятся с одной стороны, упрощая охлаждение','Там отсутствует гравитация Солнца','Там нет космического вакуума','lagrange','missions'),
    ('Что такое граница терминатора на Луне?','Линия раздела между освещённой и ночной сторонами','Самый глубокий кратер на южном полюсе','Внешняя граница магнитного поля','terminator','worlds'),
    ('Какой объект находится в центре Крабовидной туманности?','Быстро вращающийся пульсар','Красный сверхгигант','Сверхмассивная чёрная дыра','pulsar','cosmos'),
    ('С чем астрономы связывают ускоренное расширение Вселенной?','С тёмной энергией','С солнечным ветром','С давлением света звёзд','dark-energy','cosmos'),
    ('Где движутся троянские астероиды планеты?','Вблизи устойчивых точек Лагранжа L4 и L5','Только внутри атмосферы планеты','Строго по полярной орбите над полюсами','trojan','worlds'),
]

def build_guide(layout,write):
    groups=sorted({r[2] for r in GUIDE})
    cards=''.join(f'<article class="lab-panel term" id="{slug}" data-topic="{e(topic)}"><p class="section-index">{e(topic)}</p><h2>{e(name)}</h2><p>{e(text)}</p><a class="text-link" href="../{e(link)}">Подробнее ↗</a></article>' for slug,name,topic,text,link in sorted(GUIDE,key=lambda r:r[1]))
    options=''.join(f'<option>{e(g)}</option>' for g in groups)
    body=f'''<section class="chapter-hero lab-hero"><div class="wrap"><nav class="crumb" aria-label="Хлебные крошки"><a href="../index.html">Атлас</a><span>/</span><span aria-current="page">Словарь</span></nav><p class="section-index"><span>{len(GUIDE)}</span> / ТЕРМИНОВ</p><h1>Словарь космоса<span class="period">.</span></h1><p class="chapter-intro">От параллакса и поверхности Альфвена до орбитального резонанса и тёмной энергии. Короткие объяснения и маршруты к большим главам.</p><div class="lab-controls"><label>Найти термин<input type="search" id="term-query" placeholder="Например, спектр или пульсар"></label><label>Тема<select id="term-topic"><option value="">Все темы</option>{options}</select></label></div><p id="term-count" role="status"></p><a class="text-link" href="../quiz/index.html">Проверить знания в викторине ↗</a></div></section><section class="chapter-block"><div class="wrap lab-grid">{cards}</div></section><script defer src="../guide.js"></script>'''
    write('guide/index.html',layout('Словарь космоса','Справочник астрономических терминов.',body,'../','#a9d9d2'))
    parts=[]
    for i,(q,a,b,c,slug,theme) in enumerate(QUIZ_QUESTIONS):
        choices=[a,b,c]; choices=choices[i%3:]+choices[:i%3]
        parts.append(f'<fieldset class="lab-panel quiz-question" data-quiz-theme="{theme}"><legend>{i+1}. {e(q)}</legend>'+''.join(f'<label><input type="radio" name="q{i}" value="{int(v==a)}" required> {e(v)}</label>' for v in choices)+f'<p class="quiz-explanation" hidden>Ответ: {e(a)}. <a href="../guide/index.html#{slug}">Объяснение в словаре ↗</a></p></fieldset>')
    body=f'''<section class="chapter-hero lab-hero"><div class="wrap"><nav class="crumb" aria-label="Хлебные крошки"><a href="../index.html">Атлас</a><span>/</span><span aria-current="page">Викторина</span></nav><p class="section-index"><span>{len(QUIZ_QUESTIONS)}</span> / ВОПРОСОВ</p><h1>Космический экзамен<span class="period">.</span></h1><p class="chapter-intro">Выберите полный экзамен или конкретную тему, ответьте на вопросы и разберите объяснения по словарю.</p></div></section>
<section class="chapter-block"><form class="wrap" id="quiz-form"><div class="quiz-toolbar"><div class="filters" role="group" aria-label="Тема викторины"><button type="button" data-quiz-filter="all" aria-pressed="true">Все ({len(QUIZ_QUESTIONS)})</button><button type="button" data-quiz-filter="worlds" aria-pressed="false">Планеты и миры</button><button type="button" data-quiz-filter="missions" aria-pressed="false">Миссии</button><button type="button" data-quiz-filter="cosmos" aria-pressed="false">Дальний космос</button></div><p id="quiz-progress-text" class="lab-note" style="margin:0">Отвечено: 0 из {len(QUIZ_QUESTIONS)}</p></div><div class="quiz-progress-bar" aria-hidden="true"><i id="quiz-progress-fill"></i></div><div class="lab-grid">{"".join(parts)}</div><p id="quiz-score" role="status"></p><div class="lab-nav"><button class="button" type="submit">Проверить ответы</button><button class="button button-ghost" type="reset">Начать заново</button></div></form></section><script defer src="../guide.js"></script>'''
    write('quiz/index.html',layout('Космический экзамен','Тематическая викторина по астрономии из 20 вопросов.',body,'../','#bdb3ff'))
