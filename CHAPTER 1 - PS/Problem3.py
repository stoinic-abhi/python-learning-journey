# Install an external module and use it to perform an operation of your interest
# so we are installing the  external module called "pyttsx3" which turns text into speech

import pyttsx3
abhi = pyttsx3.init()
abhi.say("Hello, I am Abhi, your personal assistant. I can help you with your tasks and make your life easier")
abhi.runAndWait()

# it works fine and the text is converted into speech