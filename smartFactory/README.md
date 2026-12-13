# 🏭 피지컬AI 컴퓨팅 - 스마트팩토리편 (소공인 3일 과정)

라즈베리파이와 파이썬으로 나만의 작은 스마트 팩토리를 만드는 소공인 대상 3일 실습 과정의 코드입니다.
센서로 공정을 모니터링하고, AGV(무인 운반차)를 움직이고, 카메라와 YOLO로 불량을 검사한 뒤, 웹 대시보드로 공장 전체를 관리합니다.

## 🛠️ 실습 준비하기 (최초 1회)

```bash
cd ~
git clone https://github.com/zerotoaiot/lecture.git
cd lecture/smartFactory
```

> 💡 이미 폴더가 있다면 `cd ~/lecture/smartFactory && git pull` 로 최신 코드만 받으세요.

## 📘 교재

- [`피지컬AI컴퓨팅_공장자동화DIY_스마트팩토리_최종.pdf`](피지컬AI컴퓨팅_공장자동화DIY_스마트팩토리_최종.pdf) : 스마트팩토리편 교재 (129쪽)
- [`라즈베리파이_가상환경.pdf`](라즈베리파이_가상환경.pdf) : 라즈베리파이 가상환경(venv) 구축 안내

## 📂 폴더 구성

| 폴더 | 내용 |
| :--- | :--- |
| [`ch02_monitoring/`](ch02_monitoring/) | 공정 모니터링 기초: LED, 버튼, 부저, FND, LCD, 온습도(DHT11), 초음파, 인체감지(PIR), 가변저항 |
| [`ch04_agv/`](ch04_agv/) | AGV 만들기: 모터 테스트, 초음파 필터링, 자동 긴급제동(AEB), 카메라 테스트 |
| [`ch05_visionAI/`](ch05_visionAI/) | 비전 AI: Picamera2 촬영, YOLO 객체 탐지, 불량 검출, Flask 실시간 탐지 영상 |
| [`ch05_total/`](ch05_total/) | 통합 실습: IT 관제 서버(A)와 OT 엣지 장비(B) 연동, 대시보드 |
| [`ch06/`](ch06/) | Flask 웹 서버: Hello, 온습도 웹 모니터링, 웹으로 AGV 조종, FPV 카메라 |
| [`ch07_total_web/`](ch07_total_web/) | 최종 통합 웹 관제 시스템 |
| `yolo_detect.py`, `agv_yolo_flask.py`, `defact_detection.py` | YOLO 탐지 / 불량 검출 예제 (`ch05_visionAI/`와 같은 코드) |

## ▶️ 실행 방법

```bash
python3 ch02_monitoring/led_1.py
```

- 멈출 때는 터미널에서 **`Ctrl` + `C`** 를 누르세요.
- Flask 예제(`ch06/`, `ch07_total_web/`, `agv_yolo_flask.py` 등)는 실행 후 같은 네트워크의 브라우저에서 `http://라즈베리파이IP:5000` 으로 접속합니다.
- `ch05_total/ot_edge_B.py` 는 `SERVER_URL` 의 IP를 관제 서버(A)를 실행한 라즈베리파이의 IP로 바꾼 뒤 실행하세요.
