# import aiofiles
from io import BytesIO
import io
from fastapi import FastAPI, File, Response, Request, UploadFile, status, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
from PIL import Image
import uvicorn
from urllib.request import urlopen
import serial
import time

# Load environment variables
load_dotenv()

# Create the FastAPI instance
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

# ser = serial.Serial('/dev/tty.usbserial-0001', 115200)

@app.get("/", response_class=HTMLResponse)
def get_index() -> HTMLResponse:
  with open("index2.html") as html:
    return HTMLResponse(content=html.read())
  
@app.post("/imageupload")
async def upload_image(file: UploadFile = File(...)):
  img_data = await file.read()
  img = Image.open(BytesIO(img_data)).convert('1')

  # img = img.convert("1")

  resized_img = img.resize((250, 122), Image.LANCZOS)


  # myBuffer = io.BytesIO()

  # resized_img.save(myBuffer, format="BMP")
  # bytes_img = myBuffer.getvalue()

  lst = list(resized_img.getdata())
  print(lst)
  return JSONResponse(lst)

  # img = img.convert("1")

  # img.resize((250, 122))

  # # bitmap_data = bytearray(img.tobytes())
  # bitmap_data = img.tobitmap()

  # print(bytes_img)
  # print(len(bytes_img))

  # ser.write(bytes_img)
  # time.sleep(1)
  # print("done!")

  
  
  

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)