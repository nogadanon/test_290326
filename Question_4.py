def duplicates() -> None:
    '''
    inputs strings from user until the user enters 'quit'.
    after -> prints whether were duplicates or not.
    :return: None
    '''
    words = []
    while True:
        word = str(input('Enter a word: ').lower())
        if word == 'quit':
            break
        words.append(word)
    if any(words.count(word) > 1 for word in words):
        print('There were duplicate')
    else:
        print('There were no duplicate')

duplicates()


