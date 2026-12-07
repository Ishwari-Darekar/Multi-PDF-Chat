
import base64
from pathlib import Path
import mimetypes


# =====================================
# IMAGE CONFIGURATION
# =====================================

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "Image"


def get_image(image_name):

    image_path = IMAGE_DIR / image_name

    if not image_path.is_file():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    with open(image_path, "rb") as img:
        encoded = base64.b64encode(
            img.read()
        ).decode("utf-8")

    mime_type = mimetypes.guess_type(image_path)[0]

    if mime_type is None:
        mime_type = "image/webp"

    return f"data:{mime_type};base64,{encoded}"


# =====================================
# LOAD USER AND BOT IMAGES
# =====================================

user_image = get_image("user.webp")
bot_image = get_image("bot.webp")


# =====================================
# CSS
# =====================================

css = """
<style>

:root {
    --app-font-family: "Segoe UI Variable", "Segoe UI", "Aptos", system-ui, sans-serif;
}

.main-title,
.subtitle,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] button,
[data-testid="stTextInput"] label,
[data-testid="stTextInput"] input,
[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] button,
[data-testid="stButton"] button {
    font-family: var(--app-font-family);
}

/* =====================================
   CENTERED HEADING
===================================== */

.main-title-container {
    width: fit-content;
    max-width: 100%;
    display: flex;
    justify-content: center;
    align-items: center;
    text-align: center;
    box-sizing: border-box;

    padding: 0;
    margin: 8px auto 10px;
    gap: 10px;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    letter-spacing: -1px;
    line-height: 1.15;
}

.book-icon {
    font-size: 38px;
    display: inline-block;

    animation: bookFloat 3s ease-in-out infinite;
}

.subtitle {
    width: 100%;
    max-width: 760px;
    text-align: center;
    font-size: 15px;
    opacity: 0.75;
    margin: 0 auto 28px;
    padding: 0 12px;
    box-sizing: border-box;
    line-height: 1.6;
}

[data-testid="stSidebar"] h3 {
    font-family: "Trebuchet MS", "Segoe UI", sans-serif;
    font-size: 20px;
    font-weight: 700;
    letter-spacing: -0.015em;
    line-height: 1.3;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] label,
[data-testid="stSidebar"] [data-testid="stFileUploader"] label p {
    font-family: "Trebuchet MS", "Segoe UI", sans-serif;
    font-size: 15px;
    font-weight: 500;
    line-height: 1.55;
}

[data-testid="stFileUploaderDropzone"] {
    border-radius: 14px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.05);
}

[data-testid="stButton"] button,
[data-testid="stFileUploader"] button {
    border-radius: 12px;
    font-weight: 600;
    transition: transform 0.18s ease, box-shadow 0.18s ease;
}

[data-testid="stButton"] button:hover,
[data-testid="stFileUploader"] button:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

[data-testid="stTextInput"] input {
    transition: box-shadow 0.18s ease;
}

[data-testid="stTextInput"] [data-baseweb="input"] {
    border-radius: 12px;
    transition: box-shadow 0.18s ease;
}

[data-testid="stTextInput"] [data-baseweb="input"]:focus-within {
    box-shadow: 0 0 0 3px rgba(128, 128, 128, 0.16);
}

[data-testid="stTextInput"] label,
[data-testid="stTextInput"] label p {
    font-size: 16px;
    font-weight: 600;
    letter-spacing: 0.01em;
}

@keyframes bookFloat {
    0%, 100% {
        transform: translateY(0);
    }

    50% {
        transform: translateY(-5px);
    }
}


/* =====================================
   CHAT BOX
===================================== */

.chat-message {
    display: flex;
    align-items: flex-start;
    gap: 12px;

    padding: 16px;
    margin: 18px 0;

    border-radius: 16px;
    border: 1px solid transparent;

    position: relative;
    overflow: hidden;

    animation: chatAppear 0.45s ease;

    transition: transform 0.3s ease,
                box-shadow 0.3s ease;

    box-sizing: border-box;
}


/* =====================================
   USER CHAT
===================================== */

.chat-message.user {
    background: linear-gradient(
        115deg,
        #EEFCFA,
        #D5F8F4,
        #B8F3EC
    );

    border-color: #35B9A8;

    margin-left: 65px;

    flex-direction: row-reverse;

    border-bottom-right-radius: 5px;
}


/* =====================================
   BOT CHAT
===================================== */

.chat-message.bot {
    background: linear-gradient(
        115deg,
        #D9DCFF,
        #E9EBFF,
        #F5F5FF
    );

    border-color: #649CE0;

    margin-right: 65px;

    border-bottom-left-radius: 5px;
}


/* =====================================
   AVATAR CONTAINER
===================================== */

.chat-message .avatar {

    flex: 0 0 48px;

    width: 48px;
    height: 48px;

    min-width: 48px;
    min-height: 48px;

    border-radius: 50%;

    padding: 2px;

    display: flex;
    align-items: center;
    justify-content: center;

    overflow: hidden;

    box-sizing: border-box;
}


/* User avatar background */

.chat-message.user .avatar {
    background: linear-gradient(
        135deg,
        #35B9A8,
        #72D7C9
    );
}


/* Bot avatar background */

.chat-message.bot .avatar {
    background: linear-gradient(
        135deg,
        #649CE0,
        #A5B9F5
    );
}


/* =====================================
   USER AND BOT IMAGE FIX
===================================== */

.chat-message .avatar img {

    width: 44px !important;
    height: 44px !important;

    min-width: 44px !important;
    max-width: 44px !important;

    min-height: 44px !important;
    max-height: 44px !important;

    aspect-ratio: 1 / 1 !important;

    display: block !important;

    object-fit: cover !important;

    border-radius: 50% !important;

    border: 2px solid white !important;

    padding: 0 !important;

    margin: 0 !important;

    background: transparent !important;
}


/* =====================================
   CHAT CONTENT
===================================== */

.chat-message .chat-content {

    flex: 1;

    min-width: 0;
}

.chat-message .chat-name {

    font-size: 13px;

    font-weight: 700;

    margin-bottom: 6px;
}


/* User name */

.chat-message.user .chat-name {

    color: #075E57;

    text-align: right;
}


/* Bot name */

.chat-message.bot .chat-name {

    color: #363C87;
}


/* Message text */

.chat-message .message {

    font-size: 15px;

    line-height: 1.7;

    color: #1D2730;

    overflow-wrap: anywhere;

    white-space: pre-wrap;
}

.chat-message.bot .message {
    white-space: normal;
}

.chat-message .message p:first-child {
    margin-top: 0;
}

.chat-message .message p:last-child {
    margin-bottom: 0;
}

.chat-message .message table {
    width: 100%;
    margin: 0.75rem 0;
    border-collapse: collapse;
    table-layout: fixed;
}

.chat-message .message th,
.chat-message .message td {
    padding: 8px;
    border: 1px solid #C9D5E4;
    text-align: left;
    vertical-align: top;
    overflow-wrap: anywhere;
}

.chat-message .message th {
    background: rgba(255, 255, 255, 0.65);
}

[data-testid="stChatMessage"] {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    width: calc(100% - 65px);
    padding: 18px;
    margin: 18px 0;
    border: 1px solid transparent;
    border-radius: 20px;
    position: relative;
    overflow: hidden;
    box-sizing: border-box;
    animation: chatAppear 0.45s ease;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}

[data-testid="stChatMessage"]:has(> [data-testid="stChatMessageContent"][aria-label="Chat message from user"]) {
    background: linear-gradient(115deg, #EEFCFA 0%, #D5F8F4 48%, #B8F3EC 100%);
    border-color: #35B9A8;
    margin-left: 65px;
    flex-direction: row-reverse;
    border-bottom-right-radius: 5px;
    box-shadow: 0 8px 22px rgba(53, 185, 168, 0.16), 0 2px 6px rgba(29, 39, 48, 0.08);
}

[data-testid="stChatMessage"]:has(> [data-testid="stChatMessageContent"][aria-label="Chat message from assistant"]) {
    background: linear-gradient(115deg, #D9DCFF 0%, #E9EBFF 50%, #F5F5FF 100%);
    border-color: #649CE0;
    margin-right: 65px;
    border-bottom-left-radius: 5px;
    box-shadow: 0 8px 22px rgba(100, 156, 224, 0.16), 0 2px 6px rgba(29, 39, 48, 0.08);
}

[data-testid="stChatMessageAvatarImage"] {
    flex: 0 0 48px;
    width: 48px !important;
    height: 48px !important;
    object-fit: cover;
    border: 2px solid #649CE0;
    border-radius: 50%;
    position: relative;
    z-index: 1;
}

[data-testid="stChatMessage"]:has(> [data-testid="stChatMessageContent"][aria-label="Chat message from user"]) [data-testid="stChatMessageAvatarImage"] {
    border-color: #35B9A8;
}

[data-testid="stChatMessageContent"] {
    flex: 1;
    min-width: 0;
    position: relative;
    z-index: 1;
}

[data-testid="stChatMessageContent"] [data-testid="stMarkdownContainer"] {
    color: #1D2730;
    font-size: 15px;
    line-height: 1.7;
    overflow-wrap: anywhere;
}

[data-testid="stChatMessageContent"] .chat-name {
    font-size: 13px;
    font-weight: 700;
    margin-bottom: 6px;
}

[data-testid="stChatMessageContent"] .chat-name.user {
    color: #075E57;
    text-align: right;
}

[data-testid="stChatMessageContent"] .chat-name.assistant {
    color: #363C87;
}

[data-testid="stChatMessage"]:has(> [data-testid="stChatMessageContent"][aria-label="Chat message from user"]) [data-testid="stMarkdownContainer"] {
    text-align: right;
}

[data-testid="stChatMessageContent"] table {
    width: 100%;
    border-collapse: collapse;
    table-layout: fixed;
}

[data-testid="stChatMessageContent"] th,
[data-testid="stChatMessageContent"] td {
    padding: 8px;
    border: 1px solid #C9D5E4;
    text-align: left;
    vertical-align: top;
    overflow-wrap: anywhere;
}

[data-testid="stChatMessageContent"] th {
    background: rgba(255, 255, 255, 0.55);
}

[data-testid="stChatMessage"]:has(> [data-testid="stChatMessageContent"][aria-label="Chat message from user"]):hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 28px rgba(53, 185, 168, 0.24), 0 4px 10px rgba(29, 39, 48, 0.12);
}

[data-testid="stChatMessage"]:has(> [data-testid="stChatMessageContent"][aria-label="Chat message from assistant"]):hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 28px rgba(100, 156, 224, 0.24), 0 4px 10px rgba(29, 39, 48, 0.12);
}

@media (max-width: 768px) {
    [data-testid="stChatMessage"] {
        width: calc(100% - 12px);
        padding: 12px;
        gap: 9px;
    }

    [data-testid="stChatMessage"]:has(> [data-testid="stChatMessageContent"][aria-label="Chat message from user"]) {
        margin-left: 12px;
    }

    [data-testid="stChatMessage"]:has(> [data-testid="stChatMessageContent"][aria-label="Chat message from assistant"]) {
        margin-right: 12px;
    }

    [data-testid="stChatMessageAvatarImage"] {
        flex-basis: 40px;
        width: 40px !important;
        height: 40px !important;
    }

    [data-testid="stChatMessageContent"] [data-testid="stMarkdownContainer"] {
        font-size: 14px;
    }
}


/* User message alignment */

.chat-message.user .chat-content {

    text-align: right;
}


/* =====================================
   HOVER EFFECT
===================================== */

.chat-message:hover {

    transform: translateY(-2px);

    box-shadow:
        0 6px 18px rgba(100, 116, 139, 0.13);
}


/* =====================================
   ANIMATED GRADIENT BORDER
===================================== */

.chat-message::before {

    content: "";

    position: absolute;

    inset: 0;

    border-radius: inherit;

    padding: 1px;

    background: linear-gradient(
        120deg,
        #51C8B8,
        #91B9F5,
        #BCA5F5,
        #51C8B8
    );

    background-size: 300% 300%;

    animation: gradientMove 6s linear infinite;

    pointer-events: none;

    -webkit-mask:
        linear-gradient(#fff 0 0) content-box,
        linear-gradient(#fff 0 0);

    -webkit-mask-composite: xor;

    mask-composite: exclude;
}


@keyframes gradientMove {

    0% {
        background-position: 0% 50%;
    }

    100% {
        background-position: 300% 50%;
    }
}


/* =====================================
   MESSAGE ANIMATION
===================================== */

@keyframes chatAppear {

    from {
        opacity: 0;
        transform: translateY(10px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}


/* =====================================
   RESPONSIVE DESIGN
===================================== */

@media (max-width: 768px) {

    .main-title {
        font-size: 25px;
    }

    .book-icon {
        font-size: 26px;
    }

    .chat-message {
        padding: 12px;
        gap: 9px;
    }

    .chat-message.user {
        margin-left: 12px;
    }

    .chat-message.bot {
        margin-right: 12px;
    }

    .chat-message .avatar {

        flex: 0 0 40px;

        width: 40px;
        height: 40px;

        min-width: 40px;
        min-height: 40px;
    }

    .chat-message .avatar img {

        width: 36px !important;
        height: 36px !important;

        min-width: 36px !important;
        max-width: 36px !important;

        min-height: 36px !important;
        max-height: 36px !important;
    }

    .chat-message .message {
        font-size: 14px;
    }

}

</style>
"""


# =====================================
# BOT TEMPLATE
# =====================================

bot_template = """
<div class="chat-message bot">

    <div class="avatar">

        <img
            src="__BOT_IMAGE__"
            alt="PDF Assistant"
        >

    </div>

    <div class="chat-content">

        <div class="chat-name">
            PDF Assistant
        </div>

        <div class="message">{{MSG}}</div>

    </div>

</div>
""".replace("__BOT_IMAGE__", bot_image)


# =====================================
# USER TEMPLATE
# =====================================

user_template = """
<div class="chat-message user">

    <div class="avatar">

        <img
            src="__USER_IMAGE__"
            alt="User"
        >

    </div>

    <div class="chat-content">

        <div class="chat-name">
            You
        </div>

        <div class="message">{{MSG}}</div>

    </div>

</div>
""".replace("__USER_IMAGE__", user_image)
