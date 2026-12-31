# Journal Log: 1
I'm not too good with python, and what better way to learn than to try out something I _have no idea_ how works? 

This is simply a journal log to:
1. Make sure I'm actually learning by forcing myself to explain what I did in each session
2. Justify the hours for review

## Initial Commit:
1. I made the `journal.md`, `README.md` and `qr_code.py` files. I avoided naming it `qrcode.py` since the qrcode library has a built in file named that, and it'd cause a bunch of issues
2. Downloaded said `qrcode` and `pillow` libraries! The first to produce the code, and the second to save and load the image.
3. Imported `qrcode` in `qr_code.py` to access it.

That's it for this one!

Love, 
Meeran

# Journal Log: 2
Now, I'm gonna go ahead and start generating the QR code. For now, I'll use a string variable to store the website link, eventually making it an input bar/form so the user chooses their personal links. Website link website link.. what can I possibly use _wink wink_

The jury has decided it shall be the Crossroads home page yayayaya. So,
1. Made a string variable for the website link `website_link`.
2. Used `qrcode.QRCode()` to create the QR code. By using the parameters `version`, `box_size`, and `border`, you can control:
    (a) `version`: the size of the entire qr_code. You can use the intergers 1 to 40, where the values in other units (such as pixels) depends on your other parameters. Here's the interesting part for meh: the version number affects how long your link can be. For version `1`, your link can be up to a total of 26 alphanumerical characters (latin UPPERCASE letters, numbers, dots, and symbols), though for qr codes, this _does not include lowercase letters_. When your link contains even a single lowercase, it immediately uses `Byte Mode` where each character takes up 8 bits instead of 5.5. Hence, it'll take up more space(~45% more bits), and often times require you to push to the next grid size aka `version`. Cool af!
    
    (b) `box_size`: this one's simple: how many pixels is each "box". QR codes are made up of boxes/squares (modules), so this sets the size of it. This can affect the size of your entire qrcode, your border thickness (white margins), file size and most importantly: image quality. The higher the box_size, the sharper the image.

    (c) Finally, `border`: it's simple this one: How many modules thick the border should be. But what's the border? It's the white outer margin surrounding the exterior of the QR code. It's a buffer so the camera can properly isolate the qr code and not be confused by neighbouring text or colors. Remember when I mentioned `box_size` affects the outer margin? This is because it changes all dimensions but *proportionally*. What I mean by that is, if you set `box_size` to 4, and `border` to 5, it'll mean that there'll be 5 modules, where each module/box is 4! Hence, the total white border, would be 4 squares * 5, resulting in 20 pixels. 
3. Now that we creating the 'blank canvas' for our qrcode (the variable `qr`), we can now assign it its value, i.e link. Hence, we use `qr.add_data()` and set the argument to be `website_link`. 
4. Then, we call qr.make(), so the QR image can now be _drawn_ with all the data we've given. By adding `fit = True`, the `version` is automatically increased *if the link exceeds the limit of 26 alphanumerical characters*. So the initial value to `version` we set in step 2 is the _minimum_, but not the maximum.
5. We've generated the qr code! But now, we've got to make it an image. Which is when pillow comes in. By assigning `img` to `qr.make_image()`, it now holds a pillow object in memory, but isn't saved yet. We can use the arguments fill_color and back_color to change the colors of the qr_code! I set mine to green for fun.
6. Now, we save it. Pillow comes to the rescue again: by using `img.save()`, we can now add a file name in strings as an argument to give it a predefined file name. 


And that's a qr_code generator in barebones! Running the file, creates a `new qr_code.png` file in your directory, where each time you run the program it updates the same file with the new qrcode.

Gah, this was so much fun to do. The craziest part was despite the content/logic behing this being a little long, the overall code is pretty short! Now, I'll add user inputs for the link.

Love,
Meeran



# Journal Log: 3
Python. Is. So. Awesome. I wanted to add input so the user can input their own link, and all I had to do was replace `website_link `'s value with `Input("Please enter link")`.
So that was addition 1. For the UI, I decided on Tkinter, and will do just that right now.

1. First, we downloaded Tkinter and import `ttk` and itself in `qr_code.py`
2. Then, we create and initialize the base window by assigning `main_window` to `Tk()`
3. Then, we call `mainloop()` on the `main_window` so the program runs continuously and responds to user input. Without a loop, the screen wont't update.
4. I wanted to change the window size, so I used `.geometry` on `main_window` to specifiy the dimensions in pixels.

That's it. See ya in za next one.

Love,
Meeran

# Journal Log: 4
1. I added a title inside the window usign `Label()`. By using the parameters `font`, `text` and `padding`, I was able to style it a little. Then I assigned its `master` parameter to `main_window`, kinda like how parent elements work in HTML.
2. We add `pack()` to the `title` variable to make it show up on screen.
3. Then we added the input bar and sumbit button for the user's link. This is made up of an outer frame, an input bar inside along with the create button, setting the two latter's `master` to the first.
4. To add hierachy between the three, we start `pack()`ing them from inside out. First, we add `.pack()` to the input bar, then the create button, then the outer frame. The two are now children of the outer frame, where the input bar comes on top and the convert button below. 
5. By adding `side = left` in both the input and button's `.pack()`, it makes them be side by side horizontally rather than the initial top down. 
6. Then, I go ahead and pass the parameter `padx` and `pady` to add some padding to the left of the input bar and top padding for the outer frame.
7. tkinter doesn't have a `ttk.image()` widget to use, so we'll go ahead and import PIL (pillow is imported from it)

That's it for today, I'm getting sleepy teheh.

Love,
Meeran

# Day 2, Journal Log: 5
Ahh, what to do, I came down with the occasional depression yesterday, truly a tragedy. BUT I'M BACK, READY TO T--right, let's get back to business gogogogogo

Right, so yesterday we imported PIL so we're able to use `pillow` from it in order to display the QR Code on screen.

Forget that for now, _waves magic wand_


1. I made a `create_qr(`) function for the logic we made in journal 2, so I can call it when the button is pressed. This is done by using the parameter `command = create_qr`, leaving out `()` as python would run it immediately otherwise. Hence, the qr code can now be generated when the button's pressed.
2. Then, we made a get_link() function, where it returns the value of the user's input (`return user_link.get().strip()`). By getting the input bar's data using `.get()`, we go ahead and strip any empty spaces using `.strip()` at the end.
3. Now, we call the new `get_link()` function inside `create_qr()`, assigning it to the variable `website_link`. Hence, user input is now gained!


See ya in za next one.

Love,
Meeran