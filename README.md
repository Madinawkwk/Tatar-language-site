# Tatar-language-site
### Documentation:
What is it: the educational website for learning the Tatar language from scratch by lessons for the beginners. 
### The site provides:
-	Main page with the list of the lessons. (We want to add more lessons in future)
-	A lesson page has an audio, text and translation of the text.
-	The resource page was inspired by site Language Heroes due to its simple and minimalistic design.
-	The idea of the web site to help people who want to learn Tatar language.   

### Technical stuff: 
backend Python and Flask are used. Frontend: HTML, CSS

### Current features we have: 
Users can select a lesson from the main page. On the main page there is a title, numbered blocks of the lessons. On the lessons pages we have text, translation of the text, an audio and hyperlink to download this audio, and the hyperlink to return to the main page.

### Requirements for installation:
-	Python 3.12.6
-	Flask 3.1.2
  
Install the dependencies: 
``` pip install flask==3.1.2 ```

Run the application on terminal by: 
```python app.py```

### Needs to be added:
-	Need to add sidebar on the lesson page to see the list of lessons.
-	Add frontend using CSS. 
-	Add more lessons.
-	Record the audio.
  
### Disregarded ideas:
-	To make a lesson with the grammar rules and tasks for the users. Reason: We decided to take another method of learning languages only by reading, listening and repeating.
  
### Still thinking: 
-	About signup and tracking the number finished lessons
