# 이태희 포트폴리오

안녕하세요. 국립한국교통대학교 컴퓨터소프트웨어학과에 재학 중이며, 지능형데이터베이스연구실 학부연구생(2024.04 ~ )으로 활동하고 있는 이태희입니다. 저는 센서 데이터 수집과 전송, 영상 전처리, 이상 탐지에 관심이 있습니다.

## 프로필
- 소속: 국립한국교통대학교 컴퓨터소프트웨어학과 3학년 2학기 재학
- 연구실: 지능형데이터베이스연구실 학부연구생 (2024.04 ~ 현재)
- 관심 분야: 센서 수집 파이프라인, 데이터 스트리밍, 컴퓨터 비전 기반 객체 감지와 이상 탐지

## 희망 분야와 직무
- AIoT: 센서와 장치에서 데이터를 모으고 AI로 판단하는 시스템 개발
- AI: 영상 전처리와 모델 적용
- 정보보안: 아직 공부를 시작하기 전이지만 앞으로 배우고 싶은 분야입니다

## 기술 스택
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![C](https://img.shields.io/badge/C_(Arduino)-00979D?logo=arduino&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Raspberry Pi](https://img.shields.io/badge/Raspberry_Pi-A22846?logo=raspberrypi&logoColor=white)
![MQTT](https://img.shields.io/badge/MQTT-660066?logo=mqtt&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Flutter](https://img.shields.io/badge/Flutter-02569B?logo=flutter&logoColor=white)

| 구분 | 기술 |
|---|---|
| 언어 | Python, C(Arduino), Dart |
| 임베디드와 센서 | Arduino, ESP8266, Raspberry Pi, 환경 센서 제어 |
| AI와 비전 | OpenCV, MediaPipe Pose, scikit-learn(IsolationForest), PyTorch, 기계학습 |
| 데이터와 통신 | MQTT(Mosquitto), SQLite, Flask |
| 앱 | Flutter, WebView, Figma |

## 연구 경험
### IoT 기반 철도 환경 다구역 모니터링
- 역할: 센서 데이터 수집과 정제, MQTT 전송 파이프라인 구축
- 내용: 소음, 진동, 미세먼지 등 6종 센서 값을 단말에서 정제해 Raspberry Pi 브로커로 모으고, 구역별 상태를 관제 화면에 연동했습니다.
- 구조: 센서마다 값의 형식과 주기가 달라 단말에서 먼저 정제하고 전송은 MQTT로 통일했습니다. 여러 단말이 한 브로커에 발행하고 관제 쪽이 구독하는 구조라 구역이 늘어도 연결 방식을 바꿀 필요가 없습니다.
- 보안·민감 데이터로 코드는 비공개입니다. [요약 보기](lab-railway)

### 가변형 표지판(VMS) 이상 탐지
- 역할: OpenCV 기반 영상 전처리, 영상 차분 기반 결함 감지 보조 파이프라인 구현
- 내용: 투시 변환과 이진화로 표지판 영역을 정리하고, 재구성 모델의 오차와 영상 차분 결과를 비교해 LED 결함과 빛 변화를 구분했습니다.
- 문제와 해결: LED 단선과 소등을 현장 순찰로만 확인하고 있었고, 날씨와 빛 반사, 야간 조도 변화 때문에 정상 표지판이 결함으로 보이는 오탐이 많았습니다. 촬영 각도와 배경의 영향을 먼저 없애려고 전처리를 앞단에 두었고, 재구성 오차만으로는 조도 변화와 결함이 구분되지 않아 영상 차분 결과를 함께 비교했습니다.
- 이 연구의 코드는 저장소에 없고 내용만 요약했습니다.

### 전광판 문자 인식 CNN 전처리
- 역할: 제1저자로 3단계 전처리 설계, 성능 비교, 논문 작성과 발표
- 성과: 2026 한국컴퓨터정보학회 하계학술대회 우수논문상
- [재구현 코드와 정리 보기](lab-cnn-preprocess)

## 프로젝트
| 프로젝트 | 구분 | 핵심 내용 | 연결 직무 |
|---|---|---|---|
| [약봉투 판독반](capstone-pill-reader) | 팀 (캡스톤) | 프론트엔드, WebView 앱 이식 | AI, AIoT |
| [학교 앱 리디자인](mobile-app-redesign) | 팀 | 도서관 탭 설계와 구현 | AIoT |
| [감시 중](personal-posture-correction) | 개인 | 자세 감지 Edge 시스템 (가상 입력으로 확인한 단계) | AIoT, AI |

## 수상
- 2026 한국컴퓨터정보학회 하계학술대회 우수논문상 (2026.07)

## 현장 경험
### 우즈베키스탄 해외 현장 견학
- 해외 스마트 인프라와 산학 협력 프로젝트 현장을 참관했습니다.
- CCTV를 활용한 지능형 교통 관제와 보안 분야의 기술 동향을 배웠습니다.
- 기관 간 MOU 체결 현장을 보며 산학 협력이 이루어지는 과정을 접했습니다.

## 전공 이수 과목
- 소프트웨어 설계: 소프트웨어공학, 시스템분석및설계, 객체지향설계, 자료구조및알고리즘, 운영체제, 컴퓨터구조, 컴퓨터네트워크
- 데이터와 인공지능: 데이터베이스, 데이터분석및시각화, 데이터사이언스, 빅데이터처리, 기계학습, 고급인공지능, 인공지능소프트웨어기초
- IoT와 프로젝트: 사물인터넷, 캡스톤디자인I
