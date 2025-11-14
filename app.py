import os
import io
from flask import Flask, request, jsonify, render_template
import tensorflow as tf
import numpy as np
from utils import preprocess_image, postprocess

app = Flask(__name__)

# 모델 로딩 경로 설정 (환경 변수 사용 또는 기본값)
MODEL_PATH = os.environ.get("MODEL_PATH", "model.weights.h5")
print(f"Loading model from {MODEL_PATH} ...")

try:
    # 모델 로드
    model = tf.keras.models.load_model(MODEL_PATH)
    # 초기 예측으로 모델 로딩 확인 (warm-up)
    _ = model.predict(np.zeros((1, 28, 28, 1), dtype=np.float32), verbose=0)
    print("Model loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")


    # 모델 로드 실패 시 더미 모델 사용 (실제 환경에서는 필수)
    class DummyModel:
        def predict(self, arr, verbose=0):
            # 28x28x1 입력에 대해 10개의 임의의 확률을 반환
            probs = np.random.rand(1, 10)
            probs = probs / probs.sum(axis=1, keepdims=True)
            return probs


    model = DummyModel()
    print("Using DummyModel for simulation because actual model loading failed.")


@app.route("/predict", methods=["POST"])
def predict():
    """업로드된 이미지에 대한 예측을 수행하고 확률 배열을 반환합니다."""
    if "file" not in request.files:
        return jsonify({"error": "no file"}), 400

    f = request.files["file"]

    try:
        # 이미지 전처리 (utils.py 사용)
        arr = preprocess_image(f)

        # 예측 수행
        pred = model.predict(arr, verbose=0)

        # 예측된 확률 배열을 Python list로 변환 (0부터 9까지의 확률)
        probabilities = pred[0].tolist()

        # 최종 예측 숫자
        result_digit = postprocess(pred[0])

        # 확률 배열과 최종 예측 결과를 함께 반환
        return jsonify({
            "probabilities": probabilities,
            "prediction": result_digit
        })
    except Exception as e:
        print(f"Prediction error: {e}")
        return jsonify({"error": f"An error occurred during prediction: {str(e)}"}), 500


@app.route("/", methods=["GET"])
def index():
    """프론트엔드 템플릿을 렌더링합니다."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)