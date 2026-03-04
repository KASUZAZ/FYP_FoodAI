from flask import Flask, request, jsonify
import tensorflow as tf
import numpy as np
from PIL import Image
import io
import json

app = Flask(__name__)

# Muat turun model AI 
model = tf.lite.Interpreter(model_path="../02_AI_Model/model.tflite")
model.allocate_tensors()

# Dapatkan input dan output details
input_details = model.get_input_details()
output_details = model.get_output_details()

# Load database kalori
with open('../03_Server_Backend/database.json', 'r') as f:
    calorie_db = json.load(f)

def preprocess_image(image_bytes):
    """Proses imej untuk input model AI"""
    try:
        # Buka imej dari bytes
        image = Image.open(io.BytesIO(image_bytes))
        
        # Tukar ke RGB jika perlu
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Resize mengikut input model
        # Anda perlu tahu saiz input model sebenar
        input_shape = input_details[0]['shape']
        target_size = (input_shape[1], input_shape[2])
        
        image = image.resize(target_size)
        
        # Tukar ke numpy array
        image_array = np.array(image, dtype=np.float32)
        
        # Normalisasi jika perlu (biasanya 0-1 atau -1 hingga 1)
        image_array = image_array / 255.0
        
        # Tambah batch dimension
        image_array = np.expand_dims(image_array, axis=0)
        
        return image_array
        
    except Exception as e:
        print(f"Error processing image: {e}")
        return None

def get_food_prediction(image_array):
    """Dapatkan ramalan dari model AI"""
    try:
        # Set input tensor
        model.set_tensor(input_details[0]['index'], image_array)
        
        # Jalankan inferens
        model.invoke()
        
        # Dapatkan output
        predictions = model.get_tensor(output_details[0]['index'])
        
        # Dapatkan kelas dengan kebarangkalian tertinggi
        predicted_class = np.argmax(predictions[0])
        confidence = predictions[0][predicted_class]
        
        return predicted_class, confidence
        
    except Exception as e:
        print(f"Error in prediction: {e}")
        return None, None

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Semak jika imej dihantar
        if 'image' not in request.files:
            return jsonify({"error": "No image file provided"}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({"error": "No image selected"}), 400
        
        # Baca imej
        image_bytes = file.read()
        
        # Proses imej
        processed_image = preprocess_image(image_bytes)
        
        if processed_image is None:
            return jsonify({"error": "Failed to process image"}), 500
        
        # Dapatkan ramalan
        predicted_class, confidence = get_food_prediction(processed_image)
        
        if predicted_class is None:
            return jsonify({"error": "Failed to get prediction"}), 500
        
        # Anda perlu peta class index ke nama makanan
        # Ini tergantung pada bagaimana model dilatih
        food_classes = ["Nasi Lemak", "Epal", "Ayam Goreng", "Roti Putih"]  # Contoh
        
        if predicted_class < len(food_classes):
            food_type = food_classes[predicted_class]
        else:
            food_type = "Unknown"
        
        # Dapatkan maklumat kalori
        calories_per_100g = calorie_db.get(food_type, 0)
        
        # Kirim response
        response = {
            "food_type": food_type,
            "confidence": float(confidence),
            "calories_per_100g": calories_per_100g,
            "message": f"Detected: {food_type} ({confidence*100:.1f}% confidence)"
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "model_loaded": True})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
