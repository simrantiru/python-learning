#build a text analyzer
def text_analyzer():
  text = input('Enter your paragraph: ')

  clean_text = text.strip()

  if not clean_text:
    print('Please enter paragraph')
    return

  text_word_separate = clean_text.split()

  print("Python frequency:", text_word_separate.count("Python"))

  seen_words = []

  for word in text_word_separate:
    if word not in seen_words:
      print(word, ":", text_word_separate.count(word))
      seen_words.append(word)

  text_without_spaces = clean_text.replace(" ", "")

  character_count = len(clean_text)
  character_count_no_spaces = len(text_without_spaces)

  longest = max(text_word_separate, key=len)
  print('Longest Word: ', longest)
  print('Number of words: ', len(text_word_separate))
  print('Number of characters: ', character_count)
  print('Number of characters without spaces: ', character_count_no_spaces)

text_analyzer()


