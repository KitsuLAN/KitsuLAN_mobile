# KitsuLAN Mobile

Мобильный клиент для самостоятельных инстансов [KitsuLAN](https://github.com/KitsuLAN/KitsuLAN).
Первый целевой вариант — **Android OSS с UnifiedPush**. Исходники iOS сохранены
для следующего этапа.

**Состояние — импорт интерфейса.** Вход, сетевые вызовы и фоновая регистрация
пока используют протокол и адреса Fluxer. Не вводите учётные данные KitsuLAN.
Готовых APK, сборок iOS и официальных страниц в магазинах у этого проекта пока нет.

## С чего начать

- [План адаптации и критерии первого релиза](docs/KITSULAN_MOBILE.md)
- [Происхождение исходников и обновления](NOTICE.md)
- [Базовые контракты сервера до Р405](https://github.com/KitsuLAN/KitsuLAN/tree/2c1f0406b58bb145cb5dad8b598a0ed7737366da/proto/kitsulan)

Для работы с исходниками нужны оба закреплённых подмодуля. В чистой копии
можно проверить структуру импорта и подготовить профиль без FCM и биллинга.

```sh
git clone https://github.com/KitsuLAN/KitsuLAN_mobile.git
cd KitsuLAN_mobile
python3 tool/check_kitsulan_import.py
git submodule update --init --depth 1 dart_sdk fluxer
bash tool/prepare_android_oss.sh
```

Сценарий подготовки требует Flutter с Dart 3.12 или совместимой версией 3.x.
В исходном CI использовался Flutter 3.50.2. Для Android нужны JDK 17, Android
SDK 37, NDK и Rust для нативного Markdown. Сценарий меняет локальный профиль
зависимостей и генерирует код. Установку приложения и публикацию он не выполняет.
Вариант Gradle — `canaryUnifiedpush`. Идентификатор для отладки
`io.github.kitsulan.mobile.canary` отделён от Fluxer.

## Происхождение

Основа — [Fluxer Mobile](https://github.com/fluxerapp/flutter_client).
Сохранены [LICENSE](LICENSE), [LICENSE-APPSTORE-EXCEPTION](LICENSE-APPSTORE-EXCEPTION)
и [DCO](DCO). См. [правила участия](CONTRIBUTING.md).
Документы с суффиксом `.fluxer.md` относятся к исходному проекту.
