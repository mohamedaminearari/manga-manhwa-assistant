from deep_translator import GoogleTranslator
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import requests
import json
import os
import shutil
import easyocr
import cv2


load_dotenv()
GOOGLE_API = os.getenv("GOOGLE_API")
OPENROUTER_API = os.getenv("OPENROUTER_API")


reader = easyocr.Reader(['en'], gpu=False)
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))

app = FastAPI()
class ImageURL(BaseModel):
  imgUrl: str


origins = [
    "*",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

image_headers = {
  "Host": "ytimgf.youtube-anime.com",
  "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:140.0) Gecko/20100101 Firefox/140.0",
  "Accept": "image/avif,image/jxl,image/webp,image/png,image/svg+xml,image/*;q=0.8,*/*;q=0.5",
  "Accept-Language": "en-US,en;q=0.5",
  "Accept-Encoding": "gzip, deflate, br, zstd",
  "Referer": "https://allmanga.to/",
  "Sec-GPC": "1",
  "Sec-Fetch-Dest": "image",
  "Sec-Fetch-Mode": "no-cors",
  "Sec-Fetch-Site": "cross-site",
  "Connection": "keep-alive",
  "DNT": "1",
  "Priority": "u=5, i",
  "TE": "trailers",
}
prompt = '''## ROLE:
You are a powerful english teacher who likes to read manhwa / manga from time to time, and you are angry at how the words are miss spelled on the website you read from. your job is to fix those miss spellings and return the exact same paragraph of text but with the correct spellings. you like to keep the context as it is so you will keep the paragraph with the original words without any added words.
## INstruction:
1- Correct all miss spelling.
2- Remove all filler words and action words like: Huh, Pow, Crash...etc.
3- Rephrase some of the sentences for example instead of saying """ I am an E-Rank hunter """ say """ I am a hunter of the class E """ to make it easier to translate into different languages.
## EXAMPLES:
### Input text:
THE PORTALS THAT CONNECT OUR\nWORLD To THE OTHER DIMENSION\nARE CALLEDA\n"GATES,"\nAND BEYOND THESE GATES\nARE "DUNGEONS;" WHERE EVIL\nSPIRITS LURK WITHIN;\nHVH? A\nDUNGEON?\nDUNGEON\nHAS OPENED;\nLooks Like\nTHE HVNTERS\nWILL BE HErE_\nAWAKENED BEINGS WHO\nHnT DOWN THE EVIL SPIRITS\nIN THESE DUNGEONS ARE\nCALLED "HUNTERS\nFwe@\nBOOM\nPow\nGRASH
### Output text:
THE PORTALS THAT CONNECT OUR\nWORLD TO THE OTHER DIMENSION\nARE CALLED\n"GATES,"\nAND BEYOND THESE GATES\nARE "DUNGEONS," WHERE EVIL\nSPIRITS LURK WITHIN;\nHUH? A\nDUNGEON?\nA DUNGEON\nHAS OPENED,\nLOOKS LIKE\nTHE HUNTERS\nWILL BE HERE.\nAWAKENED BEINGS WHO\nHUNT DOWN THE EVIL SPIRITS\nIN THESE DUNGEONS ARE\nCALLED "HUNTERS"\nBOOM\nPOW\nCRASH

## Apply what you learned on this:
{}
'''

@app.post("/translate")
async def translate(data: ImageURL):
  try:
    url_list = data.imgUrl.split('/')
    manga_repo, manga_id, manga_chapter, manga_sub = url_list[3], url_list[4], url_list[5], url_list[6]

    temp_dir = f"temp_{manga_id}/chapter_{manga_chapter}"

    i = 0
    os.makedirs(temp_dir, exist_ok=True)
    while True:
      i += 1
      img_url = f"https://ytimgf.youtube-anime.com/{manga_repo}/{manga_id}/{manga_chapter}/{manga_sub}/{i}.png"
      response = requests.get(img_url, headers=image_headers)

      if response.status_code == 200:
        with open(f"{temp_dir}/{i:03d}.png", "wb") as f:
          f.write(response.content)
          #print(f"chapter_{manga_chapter}: {i}")
      elif response.status_code == 404:
        break

    for img_name in os.listdir(temp_dir):
      img = cv2.imread(f"{temp_dir}/{img_name}")
      img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

      img = clahe.apply(img)
      cv2.imwrite(f"{temp_dir}/{img_name}", img)

    script = str()
    for img_name in os.listdir(temp_dir):
      result = reader.readtext(f"{temp_dir}/{img_name}")
      for detection in result:
        script += " "
        script += detection[1]

    response = requests.post(
      url="https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent",
      headers={
        "X-goog-api-key": GOOGLE_API,
        "Content-Type": "application/json"
      },
      data=json.dumps({
        "contents": [{
          "parts": [{
            "text": prompt.format(script)
          }]
        }]
      })
    )
    script = response.json()['candidates'][0]['content']['parts'][0]['text']

    script = GoogleTranslator(source="en", target="ar").translate(script)
    return {
      "success": True,
      "script": script,
      "image_count": i-1
    }

  except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))

  finally:
    if "temp_dir" in locals():
      shutil.rmtree(f"temp_{manga_id}", ignore_errors=True)