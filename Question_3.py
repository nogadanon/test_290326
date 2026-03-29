def snake_to_camel(text: str) -> str:
    '''
    converts a string from snake_case to camelCase.
    :param text: string
    :return: camelCase string
    '''
    text = text.split('_')
    for i in range(1, len(text)):
        text[i] = text[i].capitalize()
    return ''.join(text)

print(snake_to_camel('my_variable_name'))



