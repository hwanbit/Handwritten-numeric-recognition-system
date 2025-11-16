# ✍️ 손글씨 숫자 인식 웹 서비스 (Handwritten Numeric Recognition Web Service)

MNIST 데이터셋을 사용하여 손글씨 숫자를 인식하는 딥러닝 모델을 학습시키고, 이를 웹 페이지를 통해 실시간으로 서비스하는 프로젝트입니다.
사용자가 웹에서 직접 숫자를 그리면 학습된 모델이 해당 숫자를 예측하고 결과를 보여줍니다.

-----

## 🌟 주요 기능

  * **모델 학습 (Training):** 널리 사용되는 MNIST 데이터셋을 기반으로 컨볼루션 신경망(CNN) 모델을 학습시킵니다.
  * **웹 기반 예측 (Web Prediction):** **Flask** 웹 프레임워크를 사용하여 사용자 인터페이스(HTML Canvas)를 제공하고, 실시간으로 사용자의 손글씨 이미지를 받아 모델 예측을 수행합니다.
  * **모델 관리:** 학습된 모델 가중치는 `.h5` 파일로 저장되어 웹 서비스 구동 시 재사용됩니다.
  * **학습 시각화:** 학습 과정의 정확도와 손실 변화를 그래프(`history.png`)로 시각화하여 제공합니다.

-----

## ⚙️ 시작하기 (Getting Started)

프로젝트를 로컬 환경에서 실행하기 위한 전제 조건 및 설치 방법을 안내합니다.

### 📋 전제 조건

  * **Python 3.8 이상**

### 🚀 설치

1.  **저장소 복제:**

    ```bash
    git clone https://github.com/hwanbit/handwritten-numeric-recognition-system
    cd Handwritten-numeric-recognition-system
    ```

2.  **필요 라이브러리 설치:**

    ```bash
    pip install tensorflow keras flask numpy matplotlib scikit-learn
    ```

-----

## 📖 사용 방법 (Usage)

### 1\. 모델 학습 및 가중치 저장

`train.py` 스크립트를 실행하여 모델을 학습시키고 가중치를 저장합니다.

```bash
python train.py
```

  * 이 스크립트를 실행하면 모델 학습이 진행되며, 최적의 가중치는 `checkpoints/best.weights.h5`에 최종 가중치는 `model.weights.h5`에 저장됩니다.
  * 학습 완료 후에는 `history.png` 파일에 학습 히스토리 그래프가 생성됩니다.

### 2\. 웹 서비스 실행

학습된 모델 가중치(`model.weights.h5` 또는 `checkpoints/best.weights.h5`)를 사용하여 웹 서버를 구동합니다.

```bash
python app.py
```

  * 서버가 시작되면 브라우저를 열어 다음 주소로 접속합니다.
    ```
    http://127.0.0.1:5000
    ```
  * 웹 페이지에 접속하여 캔버스에 숫자를 그린 후 예측 버튼을 클릭하면 모델의 인식 결과를 즉시 확인할 수 있습니다.

-----

## 🛠️ 프로젝트 구성

프로젝트의 주요 파일 및 디렉토리 구조입니다.

```
.
├── app.py              # Flask 웹 서비스 메인 파일. 모델 로드 및 예측 API 정의.
├── train.py            # 딥러닝 모델 학습 스크립트.
├── utils.py            # 모델 정의 및 데이터 전처리 등의 유틸리티 함수.
├── model.weights.h5    # 학습된 최종 모델 가중치 파일.
├── history.png         # 학습 시각화 결과 (손실/정확도 그래프).
├── checkpoints/
│   └── best.weights.h5 # 콜백으로 저장된 가장 성능이 좋은 모델 가중치.
├── static/             # CSS, JavaScript, 폰트 등 웹 정적 파일.
└── templates/
    └── index.html      # 손글씨 입력을 받는 웹 페이지 템플릿 (HTML Canvas).
```

-----

## 💻 사용 기술 (Tech Stack)

| 영역 | 기술 스택 |
| :--- | :--- |
| **딥러닝 프레임워크** | **TensorFlow / Keras** |
| **데이터셋** | **MNIST** (Modified National Institute of Standards and Technology database) |
| **웹 서버** | **Flask** (Python Web Framework) |
| **프론트엔드** | HTML5, CSS3, JavaScript (Canvas API 활용) |
| **개발 언어** | Python |
