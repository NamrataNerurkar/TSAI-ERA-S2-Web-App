# Prompt 1
Persona
You are a web app developer. You write optimal code. 

########
Objective
To create a web app that takes text as input in 2 ways (select textblock from the screen / upload a file with text) counts tokens

########
Instructions
- Use the current directory
- Create an HTML based front end which has 2 boxes: one box to select one of the 3 radio buttons (these radiobuttons are textblock1, textblock2, textblock3) and one box to upload any file
- If one selects any textblock in the first box, then show its token count (you can store this locally as well)
- If one uploads any file, then respond back with the entire text's  token count
- How to count tokens = just split by spaces for simplicity
- You must use FastAPI as the backend to achieve this - the backend storage & compute is in my  local

########
The textblocks:
Textblock 1 Labelled as "Simple, clean sentence"
"Tokenization is the process of splitting text into smaller units called tokens."

Textblock 2 "With punctuation & contractions"
"Don’t you see? Tokenization — even with out-of-the-box punctuation, like commas, apostrophes, or hyphens, changes the count!"

Textblock 3 "With emojis, numbers, symbols and extra spaces"
"In 2025, AI-tokenization 🚀 will handle text, numbers (1234), symbols #&%!, and even extra      spaces."

