def caesar_cipher(text, shift, mode='encrypt'):

 
    result = []
    
    if mode == 'decrypt':
        shift = -shift
        
    for char in text:
        if char.isalpha():
            # Определяем ASCII-код буквы
            code = ord(char)
            
            # Определяем базовый код для верхнего или нижнего регистра
            base = ord('A') if char.isupper() else ord('a')
            
            # Применяем сдвиг с учетом алфавита
            new_code = base + (code - base + shift) % 26
            result.append(chr(new_code))
        else:
            # Неалфавитные символы остаются без изменений
            result.append(char)
            
    return ''.join(result)
text = 'Sgd fqzrr hr zkvzxr fqddmdq nm sgd nsgdq rhcd ne sgd edmbd.'
shift = 25
print(caesar_cipher(text, shift, mode='decrypt'))

