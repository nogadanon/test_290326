
def most_common_word(story: tuple[str]) -> str:
    '''
    get short story and finds which word appears the most times.
    :param story: tuple[str] of sentence
    :return: the word that appears the most times and how many times it appears
    '''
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


story = (
    "The little fox saw the little bird and the little cat.",
    "The fox was happy because the little bird sang, and the little cat jumped.",
    "The little fox, the little bird, and the little cat became friends."
)

print(most_common_word(story))