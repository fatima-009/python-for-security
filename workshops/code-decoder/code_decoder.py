def code_decoder(notes):
    unlock_codes = []
    for note in notes:
        unlock_code = ''
        lines = note.split('\n')
        for line_index, line in enumerate(lines):
            words = line.split(' ')
            if len(words) > line_index:
                unlock_code += str(len(words[line_index]))
            else:
                unlock_code += '0'
        unlock_codes.append(unlock_code)
    return unlock_codes


note = '''Blue birds
sing at dawn
soft and warm
before the sun rises'''

note2 = 'The cat sleeps\non the sofa\nnear a window\nwhile it rains outside'
note3 = 'Hello\nthere\nmy\nfriend\ntoday'

print(code_decoder([note, note2, note3]))