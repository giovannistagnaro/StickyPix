document.addEventListener("DOMContentLoaded", (event) => {

  let send_button = document.getElementById("send_button");
  const send_image_button = document.getElementById("send_image_button");

  const image_input = document.getElementById("image-input");
  const image_output = document.getElementById("image-output");

  let imagesArray = []

  send_button.addEventListener('click', async function() {
    if ('serial' in navigator) {
      const port = await navigator.serial.requestPort();
      await port.open({ baudRate: 115200 });
  
      const text = document.getElementById('text-input').value;
      const encoder = new TextEncoderStream();
      const writableStreamClosed = encoder.readable.pipeTo(port.writable);
  
      const writer = encoder.writable.getWriter();
      await writer.write(text);
      await writer.close();
      await writableStreamClosed;
      port.close();
    } else {
      console.error("Web Serial API not supported.");
    }
  });

  // IMAGE
  

  // IMAGE UPLOAD ATTEMPTS THAT ARE NOT IN USE FOR TUTORIAL 1

  // image_input.addEventListener("change", () => {
  //   const file = image_input.files
  //   imagesArray.push(file[0])
  //   console.log("adding file")
  //   displayImages()
  // })

  // document.getElementById('image-input').addEventListener('change', async function(event) {
  //   const file = event.target.files[0];
  //   if (file) {
  //       const bitmap = await createMonochromeBitmap(file);
  //       console.log(bitmap);
  //       // sendBitmapOverSerial(bitmap);
  //   }
  // });

  // async function createMonochromeBitmap(file) {
  //   return new Promise((resolve, reject) => {
  //     const img = new Image();
  //     img.onload = () => {
  //       const canvas = document.createElement('canvas');
  //       canvas.width = 250;
  //       canvas.height = 122;
  //       const ctx = canvas.getContext('2d');
  //       ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
  //       const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
  //       const buffer = new Uint8Array((imageData.width * imageData.height) / 8).fill(0);

  //       // Convert to monochrome bitmap
  //       for (let i = 0; i < imageData.height; i++) {
  //         for (let j = 0; j < imageData.width; j++) {
  //           const index = i * imageData.width + j;
  //           const red = imageData.data[index * 4];
  //           const green = imageData.data[index * 4 + 1];
  //           const blue = imageData.data[index * 4 + 2];
  //           const alpha = imageData.data[index * 4 + 3];
  //           const average = (red + green + blue) / 3;
  //           if (average < 128) { // threshold for monochrome
  //             buffer[Math.floor(index / 8)] |= (1 << (7 - j % 8));
  //           }
  //         }
  //       }
  //       resolve(buffer);
  //     };
  //     img.onerror = reject;
  //     img.src = URL.createObjectURL(file);
  //   });
  // }

  // async function sendBitmapOverSerial(bitmap) {
  //     if ('serial' in navigator) {
  //         const port = await navigator.serial.requestPort();
  //         await port.open({ baudRate: 115200 });

  //         const writer = port.writable.getWriter();
  //         await writer.write(bitmap);
  //         await writer.close();
  //         await port.close();
  //     } else {
  //         console.error("Web Serial API not supported.");
  //     }
  // }


  // function displayImages() {
  //   console.log("displaying")
  //   let images = ""
  //   imagesArray.forEach((image, index) => {
  //     images += `<div class="image">
  //                 <img src="${URL.createObjectURL(image)}" alt="image">
  //                 <span onclick="deleteImage(${index})">&times;</span>
  //               </div>`
  //   })
  //   image_output.innerHTML = images
  // }

  // send_image_button.addEventListener('click', async function(event) {
  //   event.preventDefault();
  //   console.log("HI");
  //   // const myImageForm = new FormData(document.getElementById("image_upload_form"));
  //   // fetch("http://localhost:8000/imageupload", {
  //   //   method: 'POST',
  //   //   body: myImageForm,
  //   // })
  //   // .then(response => response.json());
  //   const image_input = document.getElementById('image-input');
  //   if (image_input.files.length > 0) {
  //     const file = image_input.files[0];
  //     const formData = new FormData();
  //     formData.append('file', file);
  //     let x = new ArrayBuffer(3050);
  //     await fetch('/imageupload', {
  //       method: 'POST',
  //       body: formData,  // Do not set `Content-Type` here
  //     })
  //     .then(response => {
  //       if (!response.ok) {
  //           throw new Error('Network response was not ok ' + response.statusText);
  //       }
  //       return response.json();
  //     })
  //     .then(data => {
  //       console.log(data);
  //       for(let i = 0 ; i < 3050 ; i++) {
  //         x[i] = data[i];
  //       }
  //       // x = data.slice(0, 3050);
  //       console.log(x);
        
  //     })
  //     .catch(error => console.error('Error:', error));
  //     const port = await navigator.serial.requestPort();
  //     await port.open({ baudRate: 115200 });
  //     const writer = port.writable.getWriter();
  //     await writer.write(x);
  //     writer.releaseLock();
  //   } else {
  //     console.error('No file selected');
  //   }
  // });

  // function deleteImage(index) {
  //   imagesArray.splice(index, 1)
  //   displayImages()
  // }

});