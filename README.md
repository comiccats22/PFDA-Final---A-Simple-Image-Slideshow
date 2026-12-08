A Simple Image Slideshow
------------------------
Published for a December 8th, 2026 due date for PFDA

https://dai.ly/k1mipM2JcwX3YINuBLU

HOW TO USE:
1. Run the project.py file
2. Here, the program will ask for a named folder on the same directory as project.py. Make sure that the inputted foldername is case-sensitive.
3. The program will now ask for an interval (in seconds) for the waiting time in-between each image. Recommended to input 3 seconds.
4. The program will now ask for any additional adjustments:
    1. "0" for unchanged
    2. "1" for Horizontal flip
    3. "2" for Grayscale
5. The code will now open a Tkinter window as the slideshow.

Some future areas for improvement would be the window size being inconsistent. If you were to get to the slideshow part, the second image will make
the window bounce over with the different image resolution. A possible fix for this would to take the biggest image size in the batch and then make all
of the others fit to center. A second area to improve on would be to give a custom error message when the named image folder isn't detected. The same
applies to leaving the interval input blank.

The program was originally created without Tkinter. This first plan made the program SPAM images endlessly that you had to manually close out
of VSCode before the PC went haywire with infinite windows opening. I have used CBT Nuggets's yt tutorial on creating the basic Tkinter window.
