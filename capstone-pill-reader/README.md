# POLARIS: 약봉투 촬영 기반 노인 다제약물 위험 스크리닝 (약봉투 판독반)

4인 팀 프로젝트

## 프로젝트 개요
여러 병원에서 받은 약봉투를 촬영해 중복, 병용금기, 용량 초과 같은 위험을 확인하는 모바일 시스템입니다. 판정은 고시 목록 대조 규칙이 하고, AI 모델은 사진 판독과 약 이름 연결에만 사용합니다.

## 개발 기간
2026.09 ~ 2026.12 (2026학년도 2학기 캡스톤디자인)

## 사용 기술
- 팀 전체: Flutter, FastAPI, PostgreSQL, ONNX Runtime, PaddleOCR 공개 가중치, LightGBM, PyTorch
- `yakbongtu_app`: Flutter, Dart, WebView(webview_flutter), HTML/CSS/JavaScript, Android

## 담당 역할 및 기여도
- 프론트엔드 개발
- 웹 화면을 Flutter 앱의 WebView로 이식
- 앱에 AI 모델을 탑재하는 기초 작업

## 앱 구성
`yakbongtu_app` 은 웹 시뮬레이터 v4.2를 WebView로 옮긴 시연용 앱입니다. 시연 데이터로 동작하며 AI 모델과 서버 연동은 포함되어 있지 않습니다.

AI 모델은 용량이 너무 큽니다. 또한 저는 연동만 맡았고 모델 자체는 제 작업 부분이 아니어서 첨부하지 않았습니다.

| 경로 | 역할 |
|---|---|
| `lib/main.dart` | WebView 표시, 뒤로 가기 연결, 외부 주소 차단, 한글 입력 처리 |
| `assets/www/index.html` | 앱 화면(웹 시뮬레이터, 글꼴 내장) |
| `android/` | Android 빌드 설정 (Gradle 9.3.1, AGP 9.1.0, Kotlin 2.4.0, Java 17) |
| `test/widget_test.dart` | 웹 파일이 앱에 포함됐는지 확인하는 테스트 |

## 실행 방법
필요 환경: Flutter SDK, Android Studio, NDK 28.2 (SDK Manager > SDK Tools > NDK (Side by side))

1. Android Studio에서 File > Open으로 `capstone-pill-reader/yakbongtu_app` 폴더를 엽니다.
2. `pubspec.yaml` 을 열고 Pub get을 누릅니다.
3. Android 에뮬레이터(예: Pixel 7) 또는 실제 기기를 선택합니다.
4. 실행(▶)을 누릅니다. 첫 빌드는 몇 분 걸립니다.

터미널에서는 `flutter pub get`, `flutter run`, `flutter test` 순서로 실행합니다.

에뮬레이터에서 한글을 입력하려면 Gboard 언어에 한국어(2벌식)를 추가한 뒤 화면 키보드를 사용합니다.

## 트러블슈팅
| 문제 | 해결 |
|---|---|
| WebView에서 한글 조합이 깨짐 | Hybrid Composition 방식으로 화면 표시 |
| Android 뒤로 가기를 누르면 앱이 바로 종료됨 | 웹의 `appBack()` 을 먼저 호출하고, 돌아갈 화면이 없을 때 종료 |
| 앱 밖 주소로 이동할 수 있음 | 앱 안 파일만 열도록 제한 |
| `flutter.sdk not set in local.properties` | Pub get 먼저 실행 |
| NDK 관련 오류 | NDK 28.2.13676358 설치 |

## 팀 결과 (최종보고서 2026.12 기준)
- 약 이름 연결: 합성 질의 4,000건에서 13.8%를 기권해 오연결을 7.8%에서 1.07%로 낮췄습니다.
- 백엔드 테스트 90건, 앱 화면 점검 244항목, 규칙 회귀 19건을 통과했습니다.
- 1순위 정확도(92.2%, 목표 95%)와 실제 약봉투 사진 검증은 과제로 남았습니다.

## 배운 내용과 경험
- 웹으로 만든 화면을 Flutter 앱으로 옮기며 웹과 네이티브를 연결하는 방법을 배웠습니다.
- 고령 사용자를 위한 화면을 만드는 프론트엔드 경험을 했습니다.
- AI 모델을 앱에 올리는 기초 작업을 하며 AI, AIoT 직무에 필요한 흐름을 접했습니다.
- 건강 정보를 다루는 서비스에서 정보보안이 중요하다는 것을 느꼈습니다.
