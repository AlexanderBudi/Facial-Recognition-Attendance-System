from fastapi import FastAPI

# 1. Initialize the API
app = FastAPI()

# 2. Create an endpoint (a URL route)
@app.get("/status")
def check_status():
    return {"message": "The AI server is running perfectly."}

# 3. Create a POST endpoint to receive data (like an image for CV)
@app.post("/analyze-frame")
def analyze_image(image_data: dict):
    # computer vision logic
    result = "Face Recognized: John Doe" 
    return {"status": "success", "result": result}