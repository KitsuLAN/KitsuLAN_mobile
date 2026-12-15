#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
for dependency in dart flutter cargo; do
  command -v "$dependency" >/dev/null || { echo "Не найден $dependency" >&2; exit 1; }
done
if [[ ! -f dart_sdk/pubspec.yaml || ! -e fluxer/.git ]]; then
  echo 'Выполните git submodule update --init dart_sdk fluxer' >&2
  exit 1
fi
dart tool/configure_build.dart --profile=oss
flutter pub get
flutter gen-l10n
dart run build_runner build
