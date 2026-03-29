
def most_common_word(story: tuple[str]) -> str:
    words = []
    _max = 0
    max_word = None
    for sentence in story:
        list1 = list(sentence.split(' '))
        words += list1
    for i in range(len(words)):
        words[i] = words[i].strip('.').strip(',').lower()
    for word in words:
        counter = words.count(word)
        if counter > _max:
            _max = counter
            max_word = word
    return f'{max_word}\n{_max} tims'




s = ("the Little fox saw.", "the fox was,")

print(most_common_word(s))