
import base64
from pathlib import Path

# Get project location
BASE_DIR = Path(__file__).resolve().parent

# Image folder
IMAGE_DIR = BASE_DIR / "Image"


def get_image(image_name):

    image_path = IMAGE_DIR / image_name

    if not image_path.exists():
        print("Available files:", list(IMAGE_DIR.glob("*")))
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    with open(image_path, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()

    return f"data:image/webp;base64,{encoded}"


# Load images
user_image = get_image("user.webp")
bot_image = get_image("bot.webp")


css = '''
<style>
.chat-message {
    padding: 1.5rem;
    border-radius: 0.5rem;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
}

.chat-message.user {
    background-color: #2b313e;
}

.chat-message.bot {
    background-color: #475063;
}

.chat-message .avatar {
    width: 20%;
}

.chat-message .avatar img {
    width: 78px;
    height: 78px;
    border-radius: 50%;
    object-fit: cover;
}

.chat-message .message {
    width: 80%;
    padding: 0 1.5rem;
    color: white;
}
'''


bot_template = f'''
<div class="chat-message bot">
    <div class="avatar">
        <img src="{bot_image}">
    </div>
    <div class="message">{{{{MSG}}}}</div>
</div>
'''


user_template = f'''
<div class="chat-message user">
    <div class="avatar">
        <img src="{user_image}">
    </div>
    <div class="message">{{{{MSG}}}}</div>
</div>
'''
