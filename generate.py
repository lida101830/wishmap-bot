import os, requests

HF_TOKEN = os.getenv("HUGGINGFACE_TOKEN")
if not HF_TOKEN:
    raise SystemExit("❌ Нет HUGGINGFACE_TOKEN")

# модель (можешь поменять на flux, например: "black-forest-labs/FLUX.1-schnell")
MODEL = "stabilityai/stable-diffusion-xl-base-1.0"

PROMPT = "Whimsical dreamy illustration, watercolor style, vibrant colors, wish-map collage look"

def generate():
    url = f"https://api-inference.huggingface.co/models/{MODEL}"
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    payload = {"inputs": PROMPT}

    print("⏳ Генерация...")
    resp = requests.post(url, headers=headers, json=payload, timeout=300)
    if resp.status_code != 200:
        print("⚠️ Ошибка:", resp.status_code, resp.text)
        return

    with open("result.png", "wb") as f:
        f.write(resp.content)
    print("🎉 Сохранил в result.png")

if __name__ == "__main__":
    generate()
