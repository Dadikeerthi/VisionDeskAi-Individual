import json
import base64
from turtle import st
from httpx_oauth.clients.google import GoogleOAuth2
from streamlit_oauth import OAuth2Component

with open("client_secret_235791353998-no6s94d2d7agujgocksbp5r9k9ppifiv.apps.googleusercontent.com.json") as f:
    config = json.load(f)["web"]

CLIENT_ID = config["client_id"]
CLIENT_SECRET = config["client_secret"]

client = GoogleOAuth2(CLIENT_ID, CLIENT_SECRET)

oauth2 = OAuth2Component(
    None,
    None,
    None,
    None,
    None,
    None,
    client=client
)

REDIRECT_URI = "http://localhost:8501"
SCOPE = "openid email profile"


def google_login():
    

    result = oauth2.authorize_button(
        name="Continue with Google",
        icon="https://www.google.com/favicon.ico",
        redirect_uri=REDIRECT_URI,
        scope=SCOPE,
        key="google",
        use_container_width=True,
    )

    if result:

        id_token = result["token"]["id_token"]

        payload = id_token.split(".")[1]
        payload += "=" * (-len(payload) % 4)

        user = json.loads(base64.b64decode(payload))

        return user

    return None