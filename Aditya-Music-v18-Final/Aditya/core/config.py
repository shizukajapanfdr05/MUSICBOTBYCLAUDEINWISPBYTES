import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Telegram Bot Credentials (apni .env se)
API_ID = int(os.getenv("API_ID", "30839254"))
API_HASH = os.getenv("API_HASH", "8421e1eb409907c0ab4f824856a64829")
BOT_TOKEN = os.getenv("BOT_TOKEN", "9186724622:AAHGkbCSLrs1_xU_VMAjYNcPI9MrJIg1i8U")
STRING_SESSION = os.getenv("STRING_SESSION", "BQHWkdYAJ6OS8ZkYA-P3ngklzAo0PVz_8UfMnUWx7L2FYrQlQUNO6H627ti7ov4OnKrOF1_SE4N-xv7-vGRTf-biklpdeyUgi2NgQeYqyumByrRprn0U2EMy4Qp8TcOFtRHb4W69axCmZcdGJLIzjJr3N6VDaemp4B9juENSRjHMV6BkDl-N0lKwKItP9iMXeyyiIL9V8SED3A90ELA7YG-3wEVxquFrCP7IogNHZSxd3WCM1-lVbOptFPem1fVVTUCp3Lqnqfj_rn3J7BvphimOgAPMxvrfyprexEo-VKmRkrTpHkw5f5eQXAVK4Yh0wkmPJxB8ZS3YzshlGnh2LIc_4SWr_AAAAAIg094lAA")
OWNER_ID = int(os.getenv("OWNER_ID", "8449796307"))
LOG_GROUP_ID = int(os.getenv("LOG_GROUP_ID", "0"))
PORT = int(os.getenv("PORT", "10000"))

# --- GitHub Worker Configuration (Wispbyte Memory Saver) ---
# Saare songs & videos aapki is repo par GitHub Actions se download honge:
GH_TOKEN = os.getenv("GH_TOKEN", "")
GH_REPO = "shizukajapanfdr05/music-worker"
GH_WORKFLOW = "fetch.yml"
GH_REF = "main"
GH_WAIT_SEC = int(os.getenv("GH_WAIT_SEC", "240"))

# --- Stream API ---
STREAM_API_BASE = os.getenv("STREAM_API_BASE", "https://shizuapigenerator.vercel.app")
STREAM_API_KEY = os.getenv("STREAM_API_KEY", "NEXOR2945535065475300")
LOCAL_STREAM = not os.getenv("STREAM_API_BASE", "").strip()

# --- Features ---
MAX_DURATION_SEC = 864000  # 10 Days Support
MAX_QUEUE = 20
VIDEO_ENABLED = os.getenv("ENABLE_VIDEO", "1") == "1"

# --- UI & Links ---
SUPPORT_URL = os.getenv("SUPPORT_URL", "https://youtube.com/@gamingwithshizuka_11421?si=v_U8v0aBVQqs7M3b")
CHANNEL_URL = os.getenv("CHANNEL_URL", "https://t.me/shizumusicbases")
OWNER_URL = os.getenv("OWNER_URL", "https://t.me/Shuzuka_Nobita")
SOURCE_URL = os.getenv("SOURCE_URL", "https://github.com/shizukajapanfdr05/Shizuka-Music-bot")
START_IMAGE_URL = os.getenv("START_IMAGE_URL", "https://graph.org/file/b01ed75a7f7bc2b600a20-583e21af8914866a53.jpg")
ASSISTANT_USERNAME = os.getenv("ASSISTANT_USERNAME", "@aryanjatav709").lstrip("@")
PING_INTERVAL = 600
RENDER_EXTERNAL_URL = ""
