"""
==========================================================
AgriVision AI
Prediction Module
Version 2.0
==========================================================
"""

import os
import json
import time
import joblib
import numpy as np
import torch

from PIL import Image

from torchvision import transforms

from model import get_feature_extractor

# ==========================================================
# DEVICE
# ==========================================================

DEVICE = torch.device(

    "cuda"

    if torch.cuda.is_available()

    else

    "cpu"

)

print()

print(f"Predictor using: {DEVICE}")

print()

# ==========================================================
# MODEL PATHS
# ==========================================================

MODEL_FOLDER = "models"

SVM_MODEL = os.path.join(

    MODEL_FOLDER,

    "svm_model.pkl"

)

CLASS_FILE = os.path.join(

    MODEL_FOLDER,

    "classes.json"

)

# ==========================================================
# LOAD FEATURE EXTRACTOR
# ==========================================================

feature_extractor = get_feature_extractor(

    DEVICE

)

feature_extractor.eval()

# ==========================================================
# LOAD SVM
# ==========================================================

if not os.path.exists(SVM_MODEL):

    raise FileNotFoundError(

        f"Missing model:\n{SVM_MODEL}"

    )

svm_model = joblib.load(

    SVM_MODEL

)

# ==========================================================
# LOAD CLASS NAMES
# ==========================================================

if not os.path.exists(CLASS_FILE):

    raise FileNotFoundError(

        f"Missing class file:\n{CLASS_FILE}"

    )

with open(

    CLASS_FILE,

    "r"

) as file:

    CLASS_NAMES = json.load(file)

# ==========================================================
# PRETTY NAMES
# ==========================================================

PRETTY_NAMES = [

    cls.replace("_", " ")

       .replace("-", " ")

       .title()

    for cls in CLASS_NAMES

]

# ==========================================================
# IMAGE TRANSFORM
# ==========================================================

transform = transforms.Compose([

    transforms.Resize(

        (224,224)

    ),

    transforms.ToTensor(),

    transforms.Normalize(

        mean=[

            0.485,

            0.456,

            0.406

        ],

        std=[

            0.229,

            0.224,

            0.225

        ]

    )

])

# ==========================================================
# IMAGE LOADER
# ==========================================================

def load_image(image_path):

    if not os.path.exists(image_path):

        raise FileNotFoundError(

            image_path

        )

    return Image.open(

        image_path

    ).convert(

        "RGB"

    )
# ==========================================================
# AI INDICATOR (1-9)
# ==========================================================

def confidence_to_ai_indicator(confidence):

    if confidence < 10:
        return 1

    elif confidence < 20:
        return 2

    elif confidence < 30:
        return 3

    elif confidence < 40:
        return 4

    elif confidence < 55:
        return 5

    elif confidence < 70:
        return 6

    elif confidence < 85:
        return 7

    elif confidence < 95:
        return 8

    return 9


# ==========================================================
# FEATURE EXTRACTION
# ==========================================================

def extract_features(image):

    image_tensor = transform(image)

    image_tensor = image_tensor.unsqueeze(0)

    image_tensor = image_tensor.to(DEVICE)

    with torch.no_grad():

        features = feature_extractor(

            image_tensor

        )

    return features.cpu().numpy()


# ==========================================================
# PREDICT IMAGE
# ==========================================================

def predict_image(image_path):

    start_time = time.time()

    image = load_image(image_path)

    features = extract_features(image)

    probabilities = svm_model.predict_proba(

        features

    )[0]

    predicted_index = np.argmax(

        probabilities

    )

    confidence = float(

        probabilities[predicted_index] * 100

    )

    disease = PRETTY_NAMES[

        predicted_index

    ]

    ai_indicator = confidence_to_ai_indicator(

        confidence

    )

    elapsed = round(

        time.time() - start_time,

        3

    )

    return {

        "disease": disease,

        "confidence": round(

            confidence,

            2

        ),

        "level": ai_indicator,

        "probabilities": probabilities.tolist(),

        "prediction_time": elapsed

    }


# ==========================================================
# QUICK PREDICT
# ==========================================================

def quick_predict(image_path):

    result = predict_image(

        image_path

    )

    return result["disease"]
# ==========================================================
# TOP 3 PREDICTIONS
# ==========================================================

def top3_predictions(image_path):

    image = load_image(image_path)

    features = extract_features(image)

    probabilities = svm_model.predict_proba(features)[0]

    indices = np.argsort(probabilities)[::-1][:3]

    results = []

    for idx in indices:

        results.append({

            "disease": PRETTY_NAMES[idx],

            "confidence": round(

                float(probabilities[idx] * 100),

                2

            )

        })

    return results


# ==========================================================
# FULL PROBABILITY TABLE
# ==========================================================

def probability_table(image_path):

    image = load_image(image_path)

    features = extract_features(image)

    probabilities = svm_model.predict_proba(features)[0]

    table = []

    for i, disease in enumerate(PRETTY_NAMES):

        table.append({

            "disease": disease,

            "confidence": round(

                float(probabilities[i] * 100),

                2

            )

        })

    table.sort(

        key=lambda x: x["confidence"],

        reverse=True

    )

    return table


# ==========================================================
# BATCH PREDICTION
# ==========================================================

def predict_multiple(image_paths):

    results = []

    for image_path in image_paths:

        try:

            prediction = predict_image(

                image_path

            )

            prediction["image_path"] = image_path

            results.append(prediction)

        except Exception as e:

            results.append({

                "image_path": image_path,

                "error": str(e)

            })

    return results


# ==========================================================
# AVERAGE CONFIDENCE
# ==========================================================

def average_confidence(results):

    if len(results) == 0:

        return 0

    total = 0

    count = 0

    for item in results:

        if "confidence" in item:

            total += item["confidence"]

            count += 1

    if count == 0:

        return 0

    return round(total / count, 2)


# ==========================================================
# MODEL INFORMATION
# ==========================================================

def model_information():

    return {

        "device": str(DEVICE),

        "feature_extractor":

            feature_extractor.__class__.__name__,

        "classifier":

            svm_model.__class__.__name__,

        "classes":

            PRETTY_NAMES,

        "total_classes":

            len(PRETTY_NAMES)

    }


# ==========================================================
# BENCHMARK
# ==========================================================

def benchmark(image_path, runs=10):

    times = []

    for _ in range(runs):

        start = time.time()

        predict_image(image_path)

        elapsed = time.time() - start

        times.append(elapsed)

    average = sum(times) / len(times)

    return {

        "runs": runs,

        "average_seconds":

            round(average, 4),

        "average_fps":

            round(1 / average, 2)

    }
    # ==========================================================
# VERIFY MODEL
# ==========================================================

def verify_model():

    info = model_information()

    print("\n====================================")
    print("AgriVision AI Model Verification")
    print("====================================")
    print(f"Device            : {info['device']}")
    print(f"Feature Extractor : {info['feature_extractor']}")
    print(f"Classifier        : {info['classifier']}")
    print(f"Classes           : {info['total_classes']}")

    print("\nSupported Diseases")

    for disease in info["classes"]:
        print(f" • {disease}")

    print("\nModel Loaded Successfully.\n")

    return True


# ==========================================================
# CLEAR GPU MEMORY
# ==========================================================

def clear_memory():

    if DEVICE.type == "cuda":

        torch.cuda.empty_cache()


# ==========================================================
# PREDICT FROM PIL IMAGE
# ==========================================================

def predict_pil_image(image):

    start = time.time()

    features = extract_features(image)

    probabilities = svm_model.predict_proba(features)[0]

    predicted = np.argmax(probabilities)

    confidence = float(probabilities[predicted] * 100)

    disease = PRETTY_NAMES[predicted]

    level = confidence_to_ai_indicator(confidence)

    elapsed = round(time.time() - start, 3)

    return {

        "disease": disease,

        "confidence": round(confidence, 2),

        "level": level,

        "probabilities": probabilities.tolist(),

        "prediction_time": elapsed

    }


# ==========================================================
# CHECK IMAGE
# ==========================================================

def is_supported_image(path):

    extensions = (

        ".jpg",

        ".jpeg",

        ".png",

        ".bmp",

        ".webp"

    )

    return path.lower().endswith(extensions)


# ==========================================================
# VERSION
# ==========================================================

def version():

    return "AgriVision AI Predictor v2.0"


# ==========================================================
# SELF TEST
# ==========================================================

if __name__ == "__main__":

    verify_model()

    sample = "sample.jpg"

    if os.path.exists(sample):

        print("Running Sample Prediction...\n")

        result = predict_image(sample)

        print("Disease")
        print(result["disease"])

        print("\nConfidence")
        print(result["confidence"])

        print("\nAI Indicator")
        print(result["level"])

        print("\nPrediction Time")
        print(result["prediction_time"])

        print("\nTop 3 Predictions")

        for prediction in top3_predictions(sample):

            print(

                prediction["disease"],

                prediction["confidence"]

            )

        print("\nBenchmark")

        print(

            benchmark(sample)

        )

    else:

        print(

            "sample.jpg not found."

        )

    clear_memory()