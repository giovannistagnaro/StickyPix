import io
from PIL import Image

def get_bitmap(my_img):
    img = Image.open(my_img)
    img = img.convert("1")

    resized_img = img.resize((122, 250), Image.LANCZOS)

    # myBuffer = io.BytesIO()

    # resized_img.save(myBuffer, format="BMP")
    # bytes_img = myBuffer.getvalue()

    # bytes_img = img.tobitmap()
    # print(bytes_img)
    # print(type(data))

    lst = list(resized_img.getdata())
    print(lst)

    # img.save('output_img.bmp', 'BMP')
    print("image has been saved!")

    return lst

get_bitmap('yoshismall.png')

# def get_len():
    

