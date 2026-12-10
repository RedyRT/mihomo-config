# mihomo-config

[English](README.md) · Русский

Skill для AI-ассистента: создание, изменение, миграция и диагностика конфигураций **mihomo / Clash.Meta**. Структура основана на `singbox-config`, но синтаксис и ограничения проверяются отдельно для mihomo.

Опорная версия — **официальный mihomo v1.19.34**. Документация сверена 10 декабря 2026 года. Версия встроенного ядра GUI важнее версии самого приложения.

## Содержимое

- [SKILL.md](SKILL.md) — точка входа и выбор нужного справочника.
- [Карта документации](references/documentation-map.md) — все **79 страниц** раздела конфигурации: 78 английских и SUB-RULE с языковым fallback; указатель полей и ссылок.
- [Общие настройки](references/config-schema.md), [DNS](references/dns-routing.md), [TUN и сетевые режимы](references/network-modes.md).
- [Протоколы](references/protocols.md), [TLS/Reality/ECH/XHTTP](references/transports-tls.md), [конвертация узлов](references/node-conversion.md), [все типы listeners](references/listeners.md).
- [Маршрутизация](references/routing.md), [группы и подписки](references/providers-groups.md), [rule providers и MRS](references/rule-sets.md).
- [Сценарии РФ и диагностика блокировок](references/russia-dpi.md), [миграция](references/migration.md), [CLI/API и диагностика](references/cookbook.md), [порядок генерации](references/workflow.md).
- [Источники и границы проверки](references/sources.md).

Основной текст skill и справочников — на английском, как в исходном skill. Ассистенту предписано отвечать на языке пользователя.

## Политика для РФ

По умолчанию выбранные домены направляются через прокси, остальное — `DIRECT`. Используется проверяемая по формату подборка ItDog Russia Inside, **не полный реестр блокировок**. Китайские правила, AliDNS/DNSPod и географический DNS-fallback не используются как настройки по умолчанию.

Полный туннель описан как отдельный вариант. Выборочная маршрутизация не скрывает весь трафик. Нет обещаний обхода мобильных белых списков, автоматического отключения TLS-проверок, глобального запрета QUIC или исключений банковских приложений.

Remnawave и конфигурация серверов Xray/Caddy не входят в skill. Протокольные входящие соединения самого mihomo покрыты как справочник с ограничениями безопасности.

## Примеры

| Файл | Назначение |
|---|---|
| [local-proxy.yaml](references/templates/local-proxy.yaml) | Локальный HTTP/SOCKS, redir-host; без захвата ОС |
| [tun-redir-host.yaml](references/templates/tun-redir-host.yaml) | TUN с реальными DNS-адресами |
| [tun-fake-ip.yaml](references/templates/tun-fake-ip.yaml) | TUN с fake-IP только для выбранных доменов |

**Это примеры, а не работающие VPN-аккаунты.** Узел использует зарезервированный адрес TEST-NET и демонстрационные параметры. Замените узел целиком данными своего сервера. Настройки TUN адаптируются под платформу; на Linux дополнительный DNS hijack требует `auto-redirect`. DNS-сервисы и загрузка списков должны быть доступны в вашей сети.

## Проверка

Требуется Python 3 и PyYAML:

```bash
python -m pip install -r requirements.txt
python scripts/validate.py
python -m unittest discover -s evals -p 'test_*.py'
python scripts/validate.py --mihomo /path/to/mihomo
```

Windows:

```powershell
python scripts/validate.py --mihomo 'C:\tools\mihomo.exe'
$env:MIHOMO_TEST_BINARY = 'C:\tools\mihomo.exe'
python -m unittest discover -s evals -p 'test_*.py'
```

Проверяются frontmatter, локальные ссылки, уникальность ключей YAML, ссылки на группы/провайдеры, типы rule providers и инварианты примеров, включая направление выбранных доменов и соответствие режима имени шаблона. `--mihomo` требует v1.19.34 и запускает `-t` в отдельных временных каталогах, исключая подмену профиля через `CLASH_CONFIG_STRING`; TUN и системный прокси не запускаются. `--rules-cache` принимает заранее загруженный `russia_inside_domain.mrs`: скрипт отдельно декодирует его как domain MRS и проверяет непустое содержимое, поскольку `-t` этого не делает.

`MIHOMO_TEST_BINARY` включает два дополнительных интеграционных теста: защиту от подмены входного конфига и отказ на пустом, постороннем или неверно типизированном MRS. Без этой переменной они пропускаются.

Проверка ядром не доказывает доступность сервера, свежую загрузку подписки, работу TUN, DNS или приложений. [Сценарии для оценки поведения ассистента](evals/scenarios.json) проверяют применение справочников отдельно от YAML.

## Установка

Скопируйте **весь каталог** `mihomo-config`, включая `references`, `scripts`, `evals` и `requirements.txt`, в каталог skills вашего инструмента. Например, для инструментов, поддерживающих общий каталог Agent Skills: `~/.agents/skills/mihomo-config/`. Следуйте соглашению конкретного клиента; один `SKILL.md` без справочников недостаточен.

Примеры запросов:

- «Сделай mihomo-конфиг для РФ: выбранные заблокированные сайты через прокси, остальное напрямую».
- «Проверь DNS-петлю и почему TUN не перехватывает приложение».
- «Перенеси эти узлы из sing-box без потери Reality/XHTTP-параметров».
- «Проверь, подходит ли этот MRS провайдер и поддерживается ли поле моим ядром».

Внешние источники использованы как справочные материалы; тексты сторонних skills не скопированы. Даты, лицензии исходных репозиториев и политика обновления: [sources.md](references/sources.md).
