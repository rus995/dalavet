# DalaVet

> AI Operations OS for Livestock Farms in Central Asia
> Telegram-bot для работников фермы (голос + фото отчёты) + AI-коучинг + manager-дашборд + встроенный AI-ветврач

[English below] | [О проекте](./PROJECT_BRIEF.md) | [Roadmap](./ROADMAP.md) | [Pitch](./PITCH.md)

**Статус проекта**: pre-hackathon scaffold. Активная разработка стартует 8 мая 2026.
**Хакатон**: [AlemPlus Hackathon](https://hackathon.alem.ai), 18–22 мая 2026, Астана.

---

## Что это

DalaVet — операционная AI-платформа для животноводческих ферм Центральной Азии. Вдохновлена моделью 4sell.ai (AI-помощник для сотрудников в реальном времени, успешный казахстанский стартап из Караганды) и адаптирована под китайскую практику цифровых ферм с фото-отчётами и AI-валидацией действий.

### Для работника фермы (Telegram-бот, голос + фото)

- **Голосовой отчёт** на казахском или русском: «Мен сегіз сиырды саудым, № 5 сиырдың сүтінде кесектер бар» / «Выдоил 8 коров, у № 5 в молоке хлопья». AI парсит, заполняет задачник дня, флагует аномалии.
- **Фото-отчёт** для визуальных задач: убрал сарай, вывел на выпас, поставил вакцинацию — фотографируешь, AI проверяет правильность через vision-модели.
- **Realtime коучинг**: «вы сказали выдоили, но не указали корову — какую?», «на фото вакцинация без бирки — переснимите».

### Для руководителя фермы (Telegram WebApp)

- Realtime-статус: какие задачи дня выполнены, какие нет, где отклонения
- Алерты в Telegram при критических событиях (потеря животного, аномалия молока, забытая вакцинация)
- KPI стада: надои, привесы, заболеваемость, экономика по каждому животному

### Для государства (бонус-модуль)

- Анонимный региональный эпидемиологический сигнал в фоне
- Heatmap-карта по районам с прогнозом вспышек на 2–4 недели
- Push в Минсельхоз / гос.ветслужбу при формирующихся вспышках

## Зачем

В Центральной Азии:
- ~800 000 животноводческих ферм
- Дефицит ветврачей (11–13 человек не хватает на каждую область РК)
- Потери от болезней скота — $200–300 млн/год
- Непрозрачность учёта блокирует кредитование и экспорт
- Запрос кооперативов на цифровизацию валидирован вебинаром AgriTech Lab Astana Hub (17.04.2026)

## Архитектура

См. [docs/architecture.md](docs/architecture.md).

## Стек

- **Backend**: Python / FastAPI
- **AI**: AlemPlus LLM API + RAG, Whisper (speech-to-text для KZ/RU), TTS
- **Computer Vision**: AlemPlus vision-модели + fallback на multimodal LLM
- **БД**: PostgreSQL
- **Worker UX**: Telegram-бот с WebApp (быстрый онбординг, нативный голос и камера)
- **Manager UX**: React + Tailwind WebApp
- **Knowledge Base**: YAML-карточки + RAG-fallback на Merck Veterinary Manual

## Knowledge Base

Папка [knowledge_base/](knowledge_base/) — структурированные карточки по 30 наиболее частым болезням скота в Центральной Азии. Глубокая курация по гайдам Минсельхоза РК, WOAH Terrestrial Manual, Merck Veterinary Manual. Каждая карточка валидируется практикующим ветврачом до публикации. См. [knowledge_base/README.md](knowledge_base/README.md).

## Команда

- **Founder, Product Lead & Domain Expert**: PhD-кандидат Northwest A&F University (Сиань, КНР), агроэкономика и менеджмент АПК. TechOrda Product Masters (KZ). Автор статьи в Agricultural Economics (CAAS, Web of Science) по производству молока в Казахстане с использованием VAR-анализа.
- **AI/LLM Engineer**: TBD (формируется к 8 мая 2026)
- **Full-stack / Mobile Developer**: TBD (формируется к 8 мая 2026)

## Пилот-клиент

Кооператив 60+ ЛПХ в Жамбылской области (Казахстан). Запрос на цифровизацию озвучен на вебинаре AgriTech Lab Astana Hub 17 апреля 2026.

## Roadmap

См. [ROADMAP.md](ROADMAP.md).

## Лицензия

MIT — см. [LICENSE](LICENSE).

## Контакт

mzk.capedu@gmail.com

---

# DalaVet (English)

> AI Operations OS for Livestock Farms in Central Asia

DalaVet is an operational AI platform for livestock farms in Kazakhstan, Kyrgyzstan, Tajikistan and Uzbekistan. Inspired by 4sell.ai (a successful Kazakh AI startup that helps employees in retail/services in real time) and adapted for the livestock domain with Chinese-style photo-based proof of work.

Workers report daily tasks via voice and photos through a Telegram bot in Kazakh and Russian. AI verifies actions in real time, flags anomalies, and triggers an embedded vet-AI module on suspected disease. Managers see a real-time dashboard of task completion, animal KPIs, and alerts. State veterinary services get an anonymous regional epidemiological signal as a bonus product.

**Why now**: 800,000+ livestock farms in Central Asia, chronic shortage of veterinarians, $200-300M annual losses to disease, opacity blocking farm credit. Cooperative pilot client validated at AgriTech Lab Astana Hub webinar (17 April 2026).

**Status**: pre-hackathon scaffold. Active development starts 8 May 2026.
