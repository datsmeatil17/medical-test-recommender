import subprocess

print("🔹 Generating dataset...")
subprocess.run(["python", "data/raw/generate_data.py"])

print("🔹 Training model...")
subprocess.run(["python", "-m", "src.model"])

print("🔹 Starting web app...")
subprocess.run(["streamlit", "run", "app/app.py"])